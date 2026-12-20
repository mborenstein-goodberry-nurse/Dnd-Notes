---
type: Creature
subtype: PC
date: 03-29-2026
campaign: Sands of Desolation
world: Astodan
summary: Former king whose kingdom was afflicted by a mind parasite.
status: Active
aliases:
- Aldren
tags: []
attitude: Helpful
alignment: null
statusAsOf: '[[Quicky Licky Thornwicky]]'
player: Ben
race: Aarakocra
class: '[[Fighter]]'
subclass: '[[Echo Knight]]'
level: 17
home: null
location: '[[Shadowfell (Astodan)]]'
affiliations: []
relations:
- person: '[[Waffles]]'
  type: Friend; committed to helping restore his desired form
  certainty: Confirmed (Session 66)
image: null
party: Shadowfell
startingLevel: 16
---
# Aldren

> [!fas-infobox] ✧ Party Member Overview
> ```dataviewjs
> const portrait = dv.current().image;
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
> **Status:** `INPUT[inlineSelect(option(Active), option(Away), option(Departed), option(Retired), option(Missing), option(Presumed Dead), option(Dead), option(Player Departed), option(Unknown)):status]`
>
> **Home:** `=this.home`
>
> **Last Known Location:** `=this.location`
>
> **Aliases:** `INPUT[inlineList:aliases]`

## Description

An Aarakocra [[Fighter]] and [[Echo Knight]], a former king whose unnamed kingdom suffered mind-altering slugs masking poverty and suffering as prosperity. He travels with [[Waffles]], his friend, and is part of the Shadowfell expedition. He can summon a sand soldier.

## Background & History

Aldren returns from the earlier Shadows Over Mourn campaign. He recounts losing family members; during his Shadowfell amnesia he recalls the deaths of his father, best friend and mother, and fears a renewed invasion of his homeland. The earlier account also mentions his brother's death. The exact chronology and present condition of his kingdom remain incompletely documented.

His Session 66 account describes mind-altering slugs masking poverty and suffering, betrayal involving family and trusted people, and the eventual removal of the parasites. His people are rebuilding, per his S66 account; resumption of kingship, current sovereignty and precise homeland location are unestablished.

## Personality & Motivations

His homeland and the losses associated with it are deeply significant to him. During magical amnesia he fears renewed devastation, though that episode is not evidence of his ordinary personality. He works closely with Waffles and helps defend the company. His longer-term personal objectives remain unestablished.

He seeks justice beyond his homeland. He promises to restore [[Waffles]] to his desired form, protect him from becoming the Fox’s minion, and keep his earlier revival private. Waffles promises to follow his lead. No reciprocal romantic feelings are established; preserve private personal knowledge in designated callouts.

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

- **[[Castlevania]] (Session 65):** Suffers Shadowfell amnesia, relives fears about his homeland and is restored by Greater Restoration, probably cast by Wynn. Carries the Beaconer Plant only provisionally (player guess).

> [!note]- Restricted S66 conversation
> - **[[Waffles cries after a rock]] (Session 66):** Recounts his homeland’s deception, privately confronts [[Waffles]] over his account, and promises to help him. Witnessed the Fox revive Waffles at the end of Shadows Over Mourn.

- **[[Rest in Embers]] (Session 67):** Investigates Ember’s Rest with Waffles and his Sand Soldier; companions aid his travel because he lacks darkvision.

- **[[Here comes Trouble, and make it Double]] (Session 72):** Helps remove parasites and rescues injured companions; uses Mold Earth to aid Caspian, identifies the soul-linked nature of the injuries and protects camp with Mordenkainen’s Private Sanctum. Challenges Waffles over his attempt to conceal a parasite.

- **[[Quicky Licky Thornwicky]] (Session 78):** Shadowfell party advancement to **Level 17** is confirmed in the opening recap (exact award timing unverified). Receives the Quicky Licky blessing and shared telepathic link.

### History, motivations and expedition
His S66 recollections include betrayal by family and trusted people, his mother's transformation and death, losses of his father, brother and best friend. During S65 amnesia he relives fears of invasion linked to Skeletor and the uncertain “Icar Legion” name, not a new confirmed invasion.
- S63 sand soldier covers retreat. S72 he recognizes the spiritual injury via a natural 20 Medicine check, helps remove parasites, shapes stairs with Mold Earth, protects camp with Mordenkainen's Private Sanctum and supports Waffles' mobility. His challenge to Waffles's concealment reflects accountability, not hostility.
- S78 temporary Quicky Licky Haste until end of day and four-person thought link. During northern spire assault proposes and uses Wall of Force, holds the barrier and drops it for extraction, then protects himself. The source of his magical abilities is not confirmed; no additional spellcasting class inferred. Sand soldier is an ability, not separate NPC. Beaconer Plant custody remains provisional.
- The promise to restore Waffles's desired form and avoid his servitude remains unresolved: [[Restore Waffles' Form]].

## Additional Details


### Unique Abilities

**Build (OOC):** Level 17 Aarakocra Echo Knight Fighter; level 16 at the S57 split, level 17 confirmed by the S78 opening recap (exact award timing unverified).
- Sand Soldier is an ability, not a separate NPC. Full statistics, action economy and resource limits are not established.
- Mold Earth and Mordenkainen's Private Sanctum (S72), and Wall of Force (S78), are demonstrated spells; their source is unknown and they do not establish another class.
- Quicky Licky's Haste until end of day and the four-person thought link (S78) were temporary, not enduring build mechanics. Lacks darkvision in the S67 scene.

### Inventory

- [[Campaigns/Sands of Desolation/Other/Beaconer Plant|Beaconer Plant]] — provisional custodian only (S65 player guess); do not assume confirmed possession.

> [!note]- Historical character metadata (OOC)
> Earlier alignment field: **Lawful Good**. Unverified legacy classification, not a current confirmed alignment.
