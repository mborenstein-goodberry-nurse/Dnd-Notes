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
- person: '[[Anyone]]'
  type: Fellow watcher
  certainty: Observed
aliases: []
summary: 'Necropolis watcher; participates in siphoning party healing to sustain the false lich. Extinguishes after its defeat; ultimate fate unknown.'
portrait: null
tags: []
---
# Everyone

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

A medium-sized glowing orb resembling an unusually large will-o’-wisp. Repeatedly asks the party’s identities. Glows faint blue whenever Diane heals a creature; as observed before Session 91; whether the watcher itself gained HP was not established. In S91 the pair’s siphoning and transfer to the false lich are confirmed. Communicates with [[Anyone]], understands Undercommon and describes its role as watching. Has triple-digit HP (exact value unknown). Origin, creature type, allegiance and full abilities unknown.

Anyone reports a composite origin involving Xerac; whether every detail applies equally to Everyone is not independently established. Everyone guides the forge expedition and promises an explanation of regenerative material.

In S90 Veldrin touches Everyone, revealing many tiny teeth beneath its shimmering appearance to him alone. His finger is bitten; the creature’s exact nature remains unknown.

> [!note]- OOC — Healing observations (Session 90)
> Mason confirms that Wiley has been counting the HP Diane heals while Everyone observes. In Session 90 the DM explicitly asks for Diane's healing amount, corrected to **74 HP**. The table connects the question to earlier healing observations; the cumulative total and purpose were not established at the S90 checkpoint. S91 confirms a pooled **292 HP** of party healing used to replenish the false lich; this does not establish the individual watchers’ HP.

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

- **[[Anyone and Everyone]] (Session 84):** Encounters the party, describes gelatinous cubes as cleaners and indicates their arrival was expected; travels beyond Organ Storage/Collection.
- **[[The Scales Tip]] (Session 85):** Greets Phoebe and Veldrin beyond the bridge and indicates the stairs.

- **[[Part of the Ship, Part of the Crew]]** — Leads the forge-bound group toward the pasture and explains the metal came from the forge.
- **[[Dying for Pie]]** — Crosses the underground lake and reaches the forge; later alerts Qhira to the arena battle.
- **[[Mother's Wrath]]** — Qhira asks for the promised explanation; discussion deferred.

- **[[Krack a Lackin]] (Session 89):** Guides the forge investigation, reports the master is present, moves away during the flood and reappears at the stairs.
- **[[Experimental Gloryholes]] (Session 90):** Veldrin discovers the teeth beneath its shimmering appearance; other observers’ perceptions are not established.

- **[[Campaigns/Sands of Desolation/Session Journal/Lich, Please|Lich, Please]] (Session 91):** Describes an early flesh-and-metal experiment as a failed test that established possibility and denies being a guide. Participates with the other watcher in collecting healing energy and replenishing the false lich. Both extinguish after its defeat; whether destroyed, released or otherwise departed remains unknown. Their last demonstrated actions were hostile; retain historical earlier attitudes in the record.

## Additional Details

*Source: A45–49, approved journals and player review; [[Batch 25 - Reconstruction Record]].*
