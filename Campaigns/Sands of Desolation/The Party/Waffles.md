---
type: Creature
subtype: PC
date: 03-29-2026
campaign: Sands of Desolation
world: Astodan
summary: Yuan-ti Crown paladin and Hexblade warlock bound to the Fox, his patron; bears a suspected affliction of uncertain nature.
status: Active
aliases: []
tags: []
attitude: Helpful
alignment: Lawful Neutral
statusAsOf: '[[Castlevania]]'
player: Mason
race: '[[Yuan Ti]]'
class:
- '[[Paladin]]'
- '[[Warlock]]'
subclass:
- '[[Oath of the Crown]]'
- '[[Hexblade Warlock]]'
level: 16
home: null
location: '[[Castle Ravenbrook]]'
affiliations: []
relations:
- person: '[[The Fox]]'
  type: Warlock patron (character-private; party disclosure unverified)
  certainty: Confirmed by player
- person: '[[Aldren]]'
  type: Romantic interest (Waffles toward Aldren; reciprocity unknown)
  certainty: Confirmed by player
image: '[[z_Assets/Sands of Desolation/Waffles Fight.jpg]]'
party: Shadowfell
startingLevel: 16
---
# Waffles

> [!fas-infobox] ✧ Party Member Overview
> ![[z_Assets/Sands of Desolation/Waffles Fight.jpg|240]]
> *Artwork by Dalton.*
>
> **Player:** `VIEW[{player}]`
>
> **Race:** `=this.race`
>
> **Class:** `$= (() => { function formatPartyClass(character) { const list = value => value == null ? [] : (Array.isArray(value) || dv.isArray(value)) ? Array.from(value) : [value]; const text = value => value == null ? "" : typeof value.markdown === "function" ? value.markdown() : String(value).trim(); const present = value => { const s = text(value); return s !== "" && s.toLowerCase() !== "null"; }; const knownSubclass = value => present(value) && text(value).toLowerCase() !== "unknown"; const classes = list(character.class); const subclasses = list(character.subclass); const classText = classes.filter(present).map(text).join("; "); const subclassText = subclasses.filter(knownSubclass).map(text).join("; "); if (!classText) return subclassText ? "Subclass: " + subclassText : "-"; if (!subclassText) return classText; if (classes.length === subclasses.length && classes.every(present)) { return classes.map((value, i) => text(value) + (knownSubclass(subclasses[i]) ? " (" + text(subclasses[i]) + ")" : "")).join("; "); } return classText + " (Subclasses: " + subclassText + ")"; } return formatPartyClass(dv.current()); })()`
>
> **Level:** `VIEW[{level}]`
>
> **Party:** `=this.party`
>
> **Status:** `VIEW[{status}]`
>
> **Home:** `=this.home`
>
> **Last Known Location:** `=this.location`

## Description

*Artwork by Dalton: Waffles casting Spirit Guardians during Shadows Over Mourn, likely in a fight against Chitines.*

A [[Yuan Ti]] adventurer who can assume a snake form or a humanoid form. He is an [[Oath of the Crown]] paladin and [[Hexblade Warlock]] whose patron is [[The Fox]]. His Crown tenets were warped by the Fox (character-specific lore confirmed by the player; wider party disclosure unverified). Thornwick detects unusual magic around him, and Frail Grim senses the lingering taint of [[The Fox]], suspecting a curse without conclusively identifying its nature.

## Background & History

Returns from Shadows Over Mourn; took a former companion’s place after the companion sacrificed himself. He joins the Shadowfell group at the party split. The nature of his suspected affliction is unresolved in the current campaign's established knowledge.

## Personality & Motivations

Waffles works closely with his friend [[Aldren]], helping him perceive their surroundings and accompanying him during danger. He canonically has romantic feelings for Aldren, which his player attributes to the Fox-warped tenets. Aldren's feelings are not established. These are character-specific facts, not evidence that the wider party knows them. His broader motives remain incompletely documented.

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



- **[[The Gay Clicker]] (Session 57):** Assigned to the Shadowfell party at the formal split; all characters advance to **level 16**.

- **[[We Go Under Mourn]] (Session 63):** Thornwick detects unusual magic resembling Wynn’s; it becomes less potent as Waffles moves away. Cause unestablished.

- **[[The Shadows Loom]] (Session 64):** Similar concentration detected again; not identified as inherently evil.

- **[[Castlevania]] (Session 65):** Frail detects the Fox’s lingering taint and suspects a curse, without determining its precise nature. Bernard suppresses his innate magic while restraining him.

## Additional Details

### Warped Oath of the Crown

> [!note]- Character-specific lore — player confirmation (December 10, 2026)
> The Fox is Waffles's warlock patron and warped his usual Crown tenets into the following (exact wording supplied by Mason):
> 1. Do not gossip about the Fox
> 2. The Fox's word is Law
> 3. Dying is gay
>
> Mason attributes Waffles's canonical romantic feelings for [[Aldren]] to these altered tenets. Whether Aldren reciprocates, whether the Fox can directly compel Waffles, the mechanical implications of the tenets, and when the wider party learned these details are not established. See [[2026-12-10 Batch 19 Waffles Supplemental Clarification]] for provenance. The generic subclass reference is unchanged.



### Unique Abilities

### Inventory

**Artwork:** Dalton’s `Waffles Fight.jpg` depicts a Shadows Over Mourn encounter, probably against Chitines. The winged serpents depict Waffles’s Spirit Guardians. Asset is embedded in this profile; local rendering remains unverified.
