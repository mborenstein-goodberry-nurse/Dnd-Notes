---
type: Creature
subtype: NPC
date: 11-27-2026
world: Astodan
campaigns:
- Sands of Desolation
status: Alive
statusAsOf: '[[Telephone with Emily (Missed Session)]]'
attitude: Hostile
location: '[[Griffin Home]]'
home: null
origin: null
affiliations: []
relations:
- person: '[[Campaigns/Sands of Desolation/The Party/Noisy Owlbear|Noisy Owlbear]]'
  type: Hostile counterpart of
  certainty: DM confirmed origin (Session 29)
- person: '[[Campaigns/Sands of Desolation/The Party/BearCrest|BearCrest]]'
  type: Pursuer and eventual victim
  certainty: S58 pursuit; observed killing S71
aliases:
- Evil Owlbear
- EOB
summary: Hostile Wild Magic counterpart of Noisy Owlbear; killed BearCrest in Griffin Home.
portrait: null
tags: []
---
# Evil Noisy Owlbear

> [!fas-infobox|right] ✧ NPC Overview
> ```dataviewjs
> const portrait = dv.current().portrait;
> if (portrait) {
>   const path = typeof portrait === "string"
>     ? portrait.replace(/^\[\[|\]\]$/g, "")
>     : portrait.path;
>   const file = app.metadataCache.getFirstLinkpathDest(path, dv.current().file.path);
>   if (file) {
>     const img = dv.el("img", "", {
>       attr: { src: app.vault.getResourcePath(file), alt: dv.current().file.name }
>     });
>     img.style.width = "100%";
>     img.style.maxHeight = "260px";
>     img.style.objectFit = "contain";
>   }
> }
> ```
> *`=this.summary`*
>
> **Status:** `INPUT[inlineSelect(option(Unknown), option(Alive), option(Undead), option(Dead), option(Missing), option(Presumed Dead)):status]`
>
> **Status As Of:** `=this.statusAsOf`
>
> **Attitude**: `INPUT[inlineSelect(option(Unknown), option(Helpful), option(Friendly), option(Indifferent), option(Mixed), option(Unhelpful), option(Hostile)):attitude]`
>
> **Last Known Location:** `=this.location`
>
> **Aliases:** `INPUT[inlineList:aliases]`

## Description

A hostile counterpart of [[Noisy Owlbear]], distinct from the original adventurer. Wiley confirms its emergence through a bad Wild Magic surge after Owlbear snorted an unidentified substance, not an established consequence of the nearby magical seeds. Its nature, independence, persistence and possible soul remain unexplained. A successful deception turned Jonks against the original; no established mind-control mechanic.

It continues to appear following the original Owlbear's death in Session 36 and kills [[BearCrest]] at an alchemist's establishment in Griffin Home in Session 71. Its chest opens into a set of jaws; no species, exact transformation or permanent creation mechanism is established.

## Relationships & Affiliations
```dataviewjs
const current = dv.current();
const affiliations = current.affiliations ?? [];

if (affiliations.length) {
    dv.table(
        ["Organization", "Status", "Certainty", "Role"],
        affiliations.map(a => [
            a.organization ?? "-",
            a.status ?? "Unknown",
            a.certainty ?? "Unknown",
            a.role || "-"
        ])
    );
}
```
```dataviewjs
const current = dv.current();
const relations = current.relations ?? [];

if (relations.length) {
    dv.header(3, "Known Personal Relationships");

    dv.table(
        ["Person", "Relationship", "Certainty"],
        relations.map(r => [
            r.person ?? "-",
            r.type ?? "Unknown",
            r.certainty ?? "Unknown"
        ])
    );
}
```
```dataviewjs
const current = dv.current();

const worldPeople = dv.pages(`"Worlds/${current.world}/People"`);

const partyMembers = dv.pages('"Campaigns"')
    .where(p =>
        p.type === "Creature" &&
        p.subtype === "PC" &&
        p.world === current.world
    );

const people = [...worldPeople, ...partyMembers]
    .filter(p =>
        p.type === "Creature" &&
        ["NPC", "PC"].includes(p.subtype) &&
        p.file.path !== current.file.path
    );

const incoming = [];

for (const person of people) {
    for (const relation of person.relations ?? []) {
        const target = relation.person;
        if (!target) continue;

        const matches =
            target.path === current.file.path ||
            String(target) === current.file.name ||
            String(target) === `[[${current.file.name}]]`;

        if (matches) {
            incoming.push({
                person: person.file.link,
                type: relation.type ?? "Unknown",
                certainty: relation.certainty ?? "Unknown"
            });
        }
    }
}

if (incoming.length) {
    incoming.sort((a, b) =>
        a.person.path.localeCompare(b.person.path)
    );

    dv.header(3, "Referenced By");

    dv.table(
        ["Person", "Their Relationship", "Certainty"],
        incoming.map(r => [
            r.person,
            r.type,
            r.certainty
        ])
    );
}
```


## Related Quests
```dataviewjs
const current = dv.current();

// Search quests across campaigns.
const quests = dv.pages('"Campaigns"')
    .where(q =>
        q.type === "Quest" &&
        q.world === current.world
    );

// Normalize arrays, Dataview DataArrays, and single values.
function toArray(value) {
    if (value == null) return [];
    if (Array.isArray(value)) return value;
    if (typeof value.array === "function") return value.array();
    return [value];
}

// Resolve a wikilink or Dataview link to its actual file.
function resolveFile(value, sourcePath) {
    if (!value) return null;

    const raw = value.path
        ? value.path
        : String(value)
            .replace(/^!?\[\[|\]\]$/g, "")
            .split("|")[0];

    return app.metadataCache.getFirstLinkpathDest(
        raw,
        sourcePath
    );
}

const results = [];

for (const quest of quests) {
    const roles = [];

    // Check whether this NPC is the quest giver.
    const giver = resolveFile(
        quest.questGiver,
        quest.file.path
    );

    if (giver?.path === current.file.path) {
        roles.push("Quest Giver");
    }

    // Check general quest involvement.
    const involved = toArray(quest.people).some(value => {
        const file = resolveFile(value, quest.file.path);
        return file?.path === current.file.path;
    });

    if (involved && !roles.includes("Quest Giver")) {
        roles.push("Involved");
    }

    if (roles.length) {
        results.push({
            quest: quest.file.link,
            campaign: quest.campaign ?? "-",
            involvement: roles.join(", "),
            status: quest.status ?? "Unknown"
        });
    }
}

if (results.length) {
    results.sort((a, b) =>
        String(a.campaign).localeCompare(String(b.campaign)) ||
        a.quest.path.localeCompare(b.quest.path)
    );

    dv.table(
        ["Quest", "Campaign", "Involvement", "Status"],
        results.map(r => [
            r.quest,
            r.campaign,
            r.involvement,
            r.status
        ])
    );
}
```
```dataviewjs
const current = dv.current();

const matchesLink = (value, target) => {
    if (!value) return false;

    if (value.path) {
        const resolved = dv.page(value.path);
        return resolved?.file.path === target.file.path ||
               value.path === target.file.path;
    }

    const name = String(value)
        .replace(/^\[\[/, "")
        .replace(/\]\]$/, "")
        .split("|")[0];

    const resolved = dv.page(name);

    return resolved?.file.path === target.file.path ||
           name === target.file.name ||
           name === target.file.path;
};

const mysteries = dv.pages('"Campaigns"')
    .where(m =>
        m.type === "Mystery" &&
        Array.from(m.people ?? [])
            .some(person => matchesLink(person, current))
    )
    .sort(m => m.file.name, "asc");

if (mysteries.length) {
    dv.header(2, "Related Mysteries");

    dv.table(
        ["Mystery", "Campaign", "Status"],
        mysteries.map(m => [
            m.file.link,
            m.campaign ?? "-",
            m.status ?? "Unknown"
        ])
    );
}
```


## Campaign History & Knowledge

- **[[Infinidungeon Explorers]] (Session 29):** Appears following the bad Wild Magic surge. Exact substance and any seed involvement remain unknown.
- **[[A Fucking Hydra of all Things...]] (Session 30):** Lies to Jonks and Nocturne that the original is evil, prompting conflict. Wiley recalls a high successful Deception roll, not a confirmed magical control ability. The player tentatively recalls the double fleeing; its destination, motives and exact conclusion remain unclear.
- **Session 36:** A separate encounter occurs during the Wastes expedition, preserved in the restricted section below; it does not establish the duplicate's exact location or wider knowledge.
- **[[All the Homies love Garth the Guild Guard]] (Session 58):** BearCrest receives the original Owlbear's axe at Thornwick's request and traces the counterpart by scent through the Griffin Empire and Gilded Lands, suggesting the Dwarven Forge. This is BearCrest's investigation, not a direct confirmed sighting.
- **[[Telephone with Emily (Missed Session)]] (Session 71):** Reveals itself after a second spine hits and paralyzes BearCrest at an alchemist’s establishment. Its chest opens into jaws and kills BearCrest. Source of the first spine, cause of the alchemist’s death, precise paralysis mechanism, and motives remain unestablished.

## Additional Details

> [!warning]- Reconstruction provenance
> Zach’s contemporaneous notes and November 27, 2026 player/DM clarification. Later outcomes and unobserved mechanics are not established here.

> [!warning]- Separate scene — Session 36 knowledge boundary
> [[Death of a Wanderer]] and [[Reconstruction/Sands of Desolation/Batch Records/Batch 12 - Reconstruction Record#Source 11|Wastes expedition]] record an unsuccessful attempt to turn Arthur and Thornwick against the party. The main party did not witness this; Diane and Weary later hear the accusations, not automatic disclosure of the whole scene. Exact location/timing unclear. Do not treat this as main-party attendance, proof of any other deception, or established allegiance change.

**Identity and status:** The original Noisy Owlbear’s death does not establish the death of the counterpart. S71 is the last observed encounter in Griffin Home. Alive is the continued-survival presumption and Hostile reflects observed antagonism, not an inferred alignment or species.
