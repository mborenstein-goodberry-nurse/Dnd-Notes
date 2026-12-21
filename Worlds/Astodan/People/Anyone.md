---
type: Creature
subtype: NPC
date: 12-14-2026
world: Astodan
campaigns:
- Sands of Desolation
status: Unknown
statusAsOf: '[[Lich, Please]]'
attitude: Hostile
location: '[[Hallowed Bastion]]'
home: null
origin: null
affiliations: []
relations:
- person: '[[Everyone]]'
  type: Fellow watcher
  certainty: Observed
- person: '[[Worlds/Astodan/People/Xerac|Xerac]]'
  type: Reported creator of composite undead
  certainty: Anyone’s own testimony S86
aliases: []
summary: 'Necropolis watcher; with its fellow watcher siphons healing to sustain the false lich in S91. Extinguishes after its defeat; ultimate fate unknown.'
portrait: null
tags: []
---
# Anyone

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

A medium-sized luminous orb resembling an unusually large will-o’-wisp. It and [[Everyone]] describe themselves as watchers, communicate with one another and understand Undercommon; the DM confirms each has triple-digit HP, with exact totals unknown. They indicate the visitors were expected and call gelatinous cubes cleaners. Grayson later recognizes both as resembling modified will-o’-wisps, distinct from the ordinary grave guides on the first level.

Anyone is associated with a doorway inscribed Anyone near four tombs labelled Heart, Mind, Body and Soul. Their contents were not inspected; an amalgamation or link to Anyone's constituents is a party theory. Hisirdoux identifies Anyone as unusual greater undead. Anyone credits Xerac with making it from many individuals, believes fulfillment of its role may free part of it, and says its master listens through the watchers. The full purpose, means of creation, loyalty, and nature of the constituent individuals remain unverified. In S91 the watchers siphon healing to sustain the false lich; both extinguish after its defeat.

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

- **[[Anyone and Everyone]] (Session 84):** Identifies itself near the four tombs; it and Everyone expect the adventurers and describe their role as watchers, cube cleaners, and things having a place. Grayson recalls earlier names and Xerac's experiments but did not see their creation. Both travel beyond the heavy door into side areas.
- **[[The Scales Tip]] (Session 85):** Greets Phoebe and Veldrin with Everyone and indicates the stairs.
- **[[Part of the Ship, Part of the Crew]] (Session 86):** Describes boiling blood as nourishment, the arena fights and death as the most direct way to meet their master. Hisirdoux's greater-undead identification and Anyone's composite creation testimony are established here.
- **[[Dying for Pie]] (Session 87):** Accompanies Phoebe, Veldrin and Grayson; natural 20 Insight finds no deception in its claimed ignorance of Leshy’s whereabouts. Says the master listens through them, without establishing surveillance mechanics.
- **[[Mother's Wrath]] (Session 88):** Present during the arena rescue.
- **[[Krack a Lackin]] (Session 89):** Discusses the dead returning as part of the dungeon; Grayson's Arcana 18 identifies both as resembling modified wisps. Withdraws during flooding and reappears at the stairs to Level 4.
- **[[Experimental Gloryholes]] (Session 90):** Accompanies the group to Level 4 and says the experiments are intended to alter life, without specifying the individual projects.

- **[[Campaigns/Sands of Desolation/Session Journal/Lich, Please|Lich, Please]] (Session 91):** Describes an early flesh-and-metal experiment as a failed test that established possibility and denies being a guide. Participates with the other watcher in collecting healing energy and replenishing the false lich. Together the watchers amass **292 HP** of healing (not either watcher’s own HP). Both extinguish after its defeat; whether destroyed, released or otherwise departed remains unknown. Their last demonstrated actions were hostile; retain historical earlier attitudes in the record.

## Additional Details

*Source: A45–49, approved journals and player review; [[Batch 25 - Reconstruction Record]].*

**Status and attitude:** Previously identified as greater undead in S86; current fate is Unknown after extinguishing in S91. Earlier Indifferent attitude reflects useful information and guidance before the demonstrated hostile actions in S91. Xerac is the reported creator; neither that testimony nor the master-listening claim proves an entire command structure, all creation mechanics or Everyone’s identical origin. [[The Watchers and the Four Tombs]] remains Partially Answered.
