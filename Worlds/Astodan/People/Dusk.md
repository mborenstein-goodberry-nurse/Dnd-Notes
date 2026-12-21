---
type: Creature
subtype: NPC
date: 12-16-2026
world: Astodan
campaigns:
- Sands of Desolation
status: Alive
statusAsOf: '[[Penny in the Air...]]'
attitude: Helpful
location: '[[Western Border Gate]]'
home: null
origin: null
affiliations: []
relations:
- person: '[[Campaigns/Sands of Desolation/The Party/Weary|Weary]]'
  type: Caretaker
  certainty: Confirmed
- person: '[[Campaigns/Sands of Desolation/The Party/Diane|Diane]]'
  type: Shared caravan caretaker
  certainty: Confirmed
aliases: []
summary: Weary’s dark bay horse; one of the two companions pulling the Aceso Aid. Left at the Western Border Gate for safety in Session 81.
portrait: null
tags: []
---
# Dusk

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

A dark bay horse belonging to [[Weary]], one of the two equine companions of [[Diane]] and [[Weary]]. Together with [[Worlds/Astodan/People/Dawn|Dawn]], pulls the [[Aceso Aid]]. Animal companion character sheets are established; exact final level and statistics are not.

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

- **[[Campaigns/Sands of Desolation/Session Journal/Session 0|Session 0]]:** The original character information sheets document the two horses and caravan before Sands of Desolation.
- **[[We Meet the Fox]] (Session 12):** The Mechanical Wonders provide feed and supplies.
- **[[A Deal Broken]] (Session 16):** Pulls the caravan when the party departs the Pirate Kingdom.
- **[[Code Names for Gay Sex]] (Session 50):** Diane frees the horses from the burning coach; they flee alive.
- **[[Campaigns/Sands of Desolation/Session Journal/Pong Lenis|Pong Lenis]] (Session 51):** Locate Creature places Dawn nearby; retrieval is not explicitly documented. Both are present again by Session 68.
- **[[Hit the Ground Running]] (Session 68):** Boofie helps encourage the horses onward. Dusk experiences hallucinations after the blood-red moon; the duration is unknown.
- **[[Old Friends, New Allies]] (Session 79):** Diane trades for studded leather horse armor for both horses.
- **[[Penny in the Air...]] (Session 81):** The party deliberately leaves both horses and the wagon at the [[Western Border Gate]] when constructing the hot air balloon, to avoid putting the horses in danger during the expedition into the [[Gilded Lands]]. No subsequent retrieval or present condition is established.

## Additional Details

### Mechanical continuity (OOC)

- **Companion:** Weary's dark bay horse; leveled animal companion sheet established, exact level and stats not verified. Batch 24 records discussion in A42 13 and A43 125–133: remembered/discussed **STR 20, INT 2, WIS 12**, and level 17 mentioned in a question, not independently verified for either individual. Do not copy these into a statblock or infer a PC-level progression. See [[Batch 24 - Reconstruction Record]].
- S79 studded leather horse armor obtained by Diane through barter, separately for both horses. No inferred armor class or extra mechanical benefit. Pulls [[Campaigns/Sands of Desolation/Other/Aceso Aid|Aceso Aid]] with the other horse; both deliberately left at Western Border Gate S81. No confirmed retrieval.

Status reflects last established alive, not a new sighting. No inferred level, additional mechanics or confirmed reunion. Sources: [[Aceso Aid]], original character sheets as recorded in [[Campaigns/Sands of Desolation/Session Journal/Session 0|Session 0]], and the session journals.

