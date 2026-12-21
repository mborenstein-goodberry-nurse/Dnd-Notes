---
type: Creature
subtype: NPC
date: 12-09-2026
world: Astodan
campaigns:
- Sands of Desolation
status: Alive
statusAsOf: '[[Lich, Please]]'
attitude: Helpful
location: '[[Hallowed Bastion]]'
home: null
origin: null
affiliations: []
relations:
- person: '[[Campaigns/Sands of Desolation/The Party/Veldrin|Veldrin]]'
  type: Companion’s caretaker
  certainty: Confirmed
aliases:
- Boofy
summary: Veldrin's enlarging moth companion.
portrait: null
tags: []
---
# Boofie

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

A moth companion of [[Veldrin]], found lonely in an abandoned castle. Veldrin has cared for earlier generations of his companions. She can increase in size and appears to try to heal wounds; the precise familiar, summoning and healing mechanics are unknown.

In S89–90 Veldrin hears Boofie’s voice through their mental connection. The link’s mechanics and origin are not established as a feat.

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


- **[[All the Homies love Garth the Guild Guard]] (Session 58):** Found in an abandoned castle and followed Veldrin from his cave. Attempts to heal Diane’s scars and helps her glide down after Reverse Gravity. Familiar/summon mechanics unknown.

- **[[What the hell happened at Tangambalanga]] (Session 60):** Comforts Collin while Weary subtly casts Healing Word, scouts the keep, and detects an unseen spectral orc; she guides Veldrin’s attacks. The healing does not establish independent healing magic.

- **[[Hit the Ground Running]] (Session 68):** Helps guide the horses onward with an Animal Handling check of 20; experiences hallucinations after the blood-red moon.

- **[[Corrupted Castle Calamity]] (Session 69):** Struck by Biara’s Chainshot alongside Veldrin for **26 fire damage** each.

- **[[What Goes Up, Must Come Down]] (Session 70):** Assists Veldrin’s descent during the fall.

- **[[Telephone with Emily (Missed Session)]] (Session 71):** Flees down the castle stairs; BearCrest and Veldrin follow.

- **[[All's Well That Ends Well]] (Session 80):** Retrieves Wasabi and reports an unseen follower responsible for dropping a brick on Veldrin; identity unknown.

- **[[Penny in the Air...]] (Session 81):** Swept away during the balloon rescue attempt.

- **[[The Penny Drops]] (Session 82):** Returns to Veldrin on the storm winds after a **[[Survival]] check of 18**; shrinks and rides in his pocket to safety.

- **[[Dying for Pie]]** — Discovers Veldrin’s mysterious pie and participates in the coliseum rescue; barely alive at the recording’s end.
- **[[Mother's Wrath]]** — Still present in carried-over initiative; no further injury or recovery confirmed.

- **[[Krack a Lackin]] / [[Experimental Gloryholes]]:** Communicates mentally with Veldrin and accompanies him through the Necropolis.

- **[[Campaigns/Sands of Desolation/Session Journal/Lich, Please|Lich, Please]] (Session 91):** Accompanies Veldrin in the throne-room fight; a nonmagical attack is ineffective against the false lich.

## Additional Details

### Mechanical continuity (OOC)

- **Companion:** enlarging moth, she/her; demonstrated size changes, gliding/fall assistance, scouting and mental communication with Veldrin. Healing attempts do not prove independent healing magic. Exact size tiers, statblock, progression, familiar/summon rules and teleport source are unknown.
- S69 sustained **26 fire damage**; barely alive at S87 recording end but later present, no verified remaining HP. S89–90 mental link and accompaniment during arrow-linked teleportation established. Dalton clarifies that accompanying the Blink Bow teleport is an existing DM allowance; no general passenger rule. Veldrin’s party-directed Telepathic feat is distinct from Boofie’s mental connection, whose origin remains unknown. No automatic level or HP inferred. See [[Reconstruction/Sands of Desolation/Grand Campaign Review/Supplemental and Deferred Evidence Disposition Register|owner-relayed Dalton clarification, December 16, 2026 (DAL-01–04)]].

*Canonical spelling: Boofie (owner confirmed). Boofy is a historical misspelling retained solely for backward link compatibility.*

Boofie uses she/her pronouns (Batch 20 player evidence and Emily’s Session 71 recording); prior masculine pronouns are superseded. Her connection to Veldrin is established; no specific feat or summoning mechanism is inferred.

