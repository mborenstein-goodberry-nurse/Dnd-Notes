---
type: Creature
subtype: NPC
date: 12-10-2026
world: Astodan
campaigns:
- Sands of Desolation
status: Missing
statusAsOf: '[[Campaigns/Sands of Desolation/Session Journal/Rest in Embers|Rest in Embers]]'
attitude: Unknown
location: '[[Worlds/Astodan/Places/Shadowfell (Astodan)|Shadowfell (Astodan)]]'
home: null
origin: null
affiliations: []
relations:
- person: '[[The Fox]]'
  type: Reported captor
  certainty: Frail Grim testimony
- person: '[[Frail Grim]]'
  type: Curator of artifacts; seeks her release
  certainty: Confirmed
- person: '[[Worlds/Astodan/People/Chalar-Nali|Chalar-Nali]]'
  type: Personal guard; reports imprisonment remains in the Shadowfell
  certainty: Char’s S67 testimony
- person: '[[Campaigns/Sands of Desolation/The Party/Wynn|Wynn]]'
  type: Former subject whom she banished
  certainty: Wynn’s S57 testimony
- person: '[[Campaigns/Sands of Desolation/The Party/Jonks|Jonks]]'
  type: Devoted follower; marked via Frail Grim and later transformed via Frell
  certainty: S65, S77–78
- person: '[[Worlds/Astodan/People/Jonks Jr|Jonks Jr]]'
  type: Deceased marked companion of Jonks
  certainty: Frail’s S65 mark; S74 death
- person: '[[Campaigns/Sands of Desolation/The Party/Jimminey|Jimminey]]'
  type: Claims she took his brother when he was eleven
  certainty: Jimminey’s S57 testimony; circumstances unknown
aliases: []
summary: Former Shadowfell ruler; reportedly imprisoned somewhere within the plane.
portrait: null
tags: []
---
# Raven Queen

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


The former ruler of the [[Shadowfell (Astodan)|Shadowfell]]. [[Wynn]] says she banished him for reasons unknown to him. The [[Shadar-Kai]] are generally loyal to her. According to [[Frail Grim]], she is bound by powerful magic in a cage made by [[The Fox]]. Her exact location and current condition are unverified.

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

- **[[Lore Galore]] (S52):** Narci reports that the Fox appeared in the Shadowfell within approximately twenty years and quickly beat back the Queen, possibly with help. The circumstances and exact date of defeat are not known.

- **[[The Gay Clicker]] (S57):** Wynn describes the Fox’s branding and her banishment of him. His family’s fate and the Queen’s reasons are not established. Jimminey says she took his brother when he was eleven; the circumstances are unrecovered.

- **[[We Go Under Mourn]] (S63):** Narci and Wynn discuss her disappearance, and the party is directed toward Castle Ravenbrook.

- **[[Castlevania]] (S65):** Frail Grim reports her captivity and seeks allies to break her chains. Frail marks both Jonks and Jonks Jr. and identifies Ozzy’s orb as a Raven Queen artifact, not proof of Ozzy’s devotion.

- **[[Rest in Embers]] (S67):** Char, a member of her personal guard, reports the Queen is imprisoned within the Shadowfell, not on another plane. Exact prison and condition remain unverified.

- **[[Back from the Break!]] (S75):** The Fox offers Jonks a chance to see JJ again; the connection to the Queen is revealed, but terms and JJ’s soul destination remain unknown.

- **[[A Change of Feathers]] (S77) and [[Quicky Licky Thornwicky]] (S78):** Frell marks Jonks and transforms his features; he is described in the recap as fully devoted to the Raven Queen. This does not establish that she has been released or acted directly.

## Additional Details

Missing denotes unavailable whereabouts, not confirmed death or proof that the imprisonment account is independently verified.

The broad Shadowfell location refers to Char’s report, not a verified prison location. Frell’s association does not establish direct employment or orders from the Queen; Ozzy’s possession of her orb does not establish worship. The disappearance of fox-like features does not prove the Queen personally transformed Jonks or completely removed the Fox’s influence. See [[The Raven Queen's Imprisonment]] and [[Free the Raven Queen]].
