---
type: Creature
subtype: PC
date: 03-31-2026
campaign: Sands of Desolation
world: Astodan
summary: 'Shadar-Kai realm wanderer introduced in Session 49; Divine Soul sorcerer with unusual green healing magic and an unresolved curse.'
status: Active
aliases:
- Wynn
- Wynn Vozen
tags: []
alignment: Neutral
attitude: Friendly
statusAsOf: '[[Campaigns/Sands of Desolation/Session Journal/Thornwick Fingered Gideon... TO DEATH!!!|Thornwick Fingered Gideon... TO DEATH!!!]]'
player: Zach
race: '[[The Wanderer''s Guide to the Multiverse/Races/Shadar-Kai|Shadar-Kai]]'
class: '[[The Wanderer''s Guide to the Multiverse/Classes/Sorcerer/Sorcerer|Sorcerer]]'
subclass: '[[The Wanderer''s Guide to the Multiverse/Classes/Sorcerer/Divine Soul|Divine Soul]]'
level: 15
home: null
location: '[[Worlds/Astodan/Places/Gaia''s Cradle|Gaia''s Cradle]]'
affiliations: []
relations: []
image: null
startingLevel: 14
---
# Wynn

> [!fas-infobox] ✧ Party Member Overview
> **Player:** `VIEW[{player}]`
>
> **Race:** `=this.race`
>
> **Class:** `$= (() => { function formatPartyClass(character) { const list = value => value == null ? [] : (Array.isArray(value) || dv.isArray(value)) ? Array.from(value) : [value]; const text = value => value == null ? "" : typeof value.markdown === "function" ? value.markdown() : String(value).trim(); const present = value => { const s = text(value); return s !== "" && s.toLowerCase() !== "null"; }; const knownSubclass = value => present(value) && text(value).toLowerCase() !== "unknown"; const classes = list(character.class); const subclasses = list(character.subclass); const classText = classes.filter(present).map(text).join("; "); const subclassText = subclasses.filter(knownSubclass).map(text).join("; "); if (!classText) return subclassText ? "Subclass: " + subclassText : "-"; if (!subclassText) return classText; if (classes.length === subclasses.length && classes.every(present)) { return classes.map((value, i) => text(value) + (knownSubclass(subclasses[i]) ? " (" + text(subclasses[i]) + ")" : "")).join("; "); } return classText + " (Subclasses: " + subclassText + ")"; } return formatPartyClass(dv.current()); })()`
>
> **Level:** `VIEW[{level}]`
>
> **Status:** `INPUT[inlineSelect(option(Active), option(Away), option(Departed), option(Retired), option(Missing), option(Presumed Dead), option(Dead), option(Player Departed), option(Unknown)):status]`
>
> **Home:** `=this.home`
>
> **Last Known Location:** `=this.location`

## Description

Pale skin, fair mid-length hair, vest over a white shirt, loose tie and cane. His arm tattoo reads “never bend nor break”; fox ears are described near the left side of his neck at the collar. Their nature is unknown. His healing magic appears green and necrotic-like. He is described as cursed; details remain unknown.


## Background & History


## Personality & Motivations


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

    // Check whether this Character is the quest giver.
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
    dv.header(2, "Related Quests");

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

- **[[Campaigns/Sands of Desolation/Session Journal/The Whole Burrito|The Whole Burrito]] (Session 49):** Joins the party at [[Worlds/Astodan/Places/Yomen's Rest|Yomen's Rest]] as a wanderer between realms. Visits Renline, seeks an apothecary and goes to [[Worlds/Astodan/Places/Drinkie Pad|Drinkie Pad]] with [[Campaigns/Sands of Desolation/The Party/Diane|Diane]] and [[Campaigns/Sands of Desolation/The Party/Weary|Weary]]. Meets [[Worlds/Astodan/People/Pong Lenis|Pong Lenis]] and hears of [[Worlds/Astodan/People/Cascade|Cascade]].

- **[[Campaigns/Sands of Desolation/Session Journal/Code Names for Gay Sex|Code Names for Gay Sex]] (Session 50):** Helps Diane contain the burning cart, obtains a wanted poster depicting Jonks’s mask and heals Weary. A surge permanently reduces a Strength modifier by two; player considers Wynn the probable recipient, not confirmed.

- **[[Campaigns/Sands of Desolation/Session Journal/Pong Lenis|Pong Lenis]] (Session 51):** Identifies himself as a Divine Soul sorcerer and recognizes that the [[Campaigns/Sands of Desolation/Other/Rejuvenation Engine|Rejuvenation Engine]] appears hungry; helps the party investigate its feeding behavior.

- **[[Campaigns/Sands of Desolation/Session Journal/Lore Galore|Lore Galore]] (Session 52):** Feels discomfort upon inspecting the [[Campaigns/Sands of Desolation/Other/The Fox's Cursed Coins|The Fox's Cursed Coins]] in Zorth’s shop and tries unsuccessfully to persuade Weary to relinquish them. Draws the fox-head symbol for [[Worlds/Astodan/People/Narci|Narci]] and identifies [[Worlds/Astodan/People/The Fox|The Fox]] as the entity that banished him here. Its reasons and the means of returning home remain unknown. Learns of [[Worlds/Astodan/People/Sylas|Sylas]]’s historical work as an armorer and mechanic for [[Worlds/Astodan/Organizations/Arcana Unleashed|Arcana Unleashed]]; the next session’s recap explicitly distinguishes this as new information for Wynn rather than for the entire party.

- **[[Campaigns/Sands of Desolation/Session Journal/Let us Battle!|Let us Battle!]] (Session 53):** Casts Sunburst against enemy forces and siege towers.

- **[[Campaigns/Sands of Desolation/Session Journal/The Battle Rages On|The Battle Rages On]] (Session 54):** Heals [[Campaigns/Sands of Desolation/Other/Soren|Soren]], briefly turns into a rabbit, then participates in the east-gate defense.

- **[[Campaigns/Sands of Desolation/Session Journal/Bring Back Bang!|Bring Back Bang!]] (Session 55):** Receives Godric’s Blessing; effects and duration unknown to the party. Player attendance is uncertain, but character involvement is recorded.

- **[[Campaigns/Sands of Desolation/Session Journal/Thornwick Fingered Gideon... TO DEATH!!!|Thornwick Fingered Gideon... TO DEATH!!!]] (Session 56):** Likely present at the final battle (DM recollection); individual actions unknown.

## Additional Details


### Unique Abilities

### Inventory

> [!warning]- Reconstruction provenance (OOC)
> Class/subclass explicitly recorded in the later original journal *Pong Lenis* (November 14, 2025; canonical Session 51); metadata only, not earlier in-character knowledge. Working starting level 14 inferred from party progression. The placeholder’s earlier “banished” summary is not established at introduction; Wynn explicitly identifies the Fox as the entity that banished him in Session 52. Further circumstances remain unknown.
