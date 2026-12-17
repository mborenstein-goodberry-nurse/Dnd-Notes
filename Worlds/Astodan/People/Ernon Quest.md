---
type: Creature
subtype: NPC
date: 11-05-2026
world: Astodan
campaigns:
- Sands of Desolation
status: Alive
statusAsOf: '[[Hit the Ground Running]]'
attitude: Helpful
location: '[[Tangambalanga]]'
home: '[[Tangambalanga]]'
origin: null
affiliations: []
relations:
- person: '[[Weary]]'
  type: Son
  certainty: Confirmed
- person: '[[Divari Quest]]'
  type: Wife
  certainty: Confirmed
- person: '[[Warrick]]'
  type: Son
  certainty: Confirmed
- person: '[[Campaigns/Sands of Desolation/The Party/Diane|Diane]]'
  type: Daughter-in-law
  certainty: Confirmed
- person: '[[Worlds/Astodan/People/Wonder|Wonder]]'
  type: Daughter-in-law
  certainty: Confirmed
- person: '[[Worlds/Astodan/People/Wraith King|Wraith King]]'
  type: Probable former captor
  certainty: Matching S60/62 descriptions; identity inferred
- person: '[[Worlds/Astodan/People/Collin Moore|Collin Moore]]'
  type: Adversary who claims to have tormented the captives
  certainty: Collin’s claim S62; parents deny seeing a child
aliases: []
summary: Weary's father; found alive and freed from Weary's Keep.
portrait: null
tags: []
---
# Ernon Quest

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

Ernon Quest is named as [[Weary]]'s father and [[Divari Quest]]'s husband in the recovered original notes. He is described there as a **blue male tiefling**. His family operated a prominent metalworking business in [[Tangambalanga]], [[Griffin Empire]].

*Source: original Google Docs notes, p. 38; family background from the player's retrospective account, 2026-11-05.*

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
        String(q.status ?? "").trim().toLowerCase() !== "undiscovered" &&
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

Ernon tried to help [[Weary]] cope with Wild Magic surges, including experiments with a blood vial and forbidding Weary from casting spells in an effort to control the surges. After a confrontation between Weary and [[Warrick]] caused a catastrophic surge, Weary ran away but remained in written contact with his parents. During the year before Sands of Desolation, letters from his parents stopped. Weary and [[Diane]] traveled home and found the family missing. Their fate was an **open mystery at the start of [[It Begins...|Session 1]]**; The later outcome is recorded below.

See [[The Disappearance of Weary's Family]].

- **[[What the hell happened at Tangambalanga]] (Session 60):** Found alive in the bone-cell dungeon beneath the manor with [[Divari Quest]]. Ernon prepares a makeshift shiv to defend himself; protective abjuration prevents escape; [[Weary]] promises to return and urges them to trust [[Warrick]].

- **[[Collin Fucks Me In-Game]] (Session 62):** Freed after the corruption subsides. Ernon explains that they feared [[Warrick]], hid in the mountains, then descended after hearing of newly available land; a wraith imprisoned them. The captor rarely spoke and did not harm them. Ernon receives a sending stone from [[Weary]] to maintain contact.

- **[[Hit the Ground Running]] (Session 68):** The original journal records the parents reunited with [[Weary]] during the town’s recovery; no reunion or reconciliation with their other son [[Warrick]] is established here.

## Additional Details


> [!warning]- ✧ Out-of-Character Knowledge
> *Player-only information. Record the source of each revelation and do not treat it as party knowledge.*
