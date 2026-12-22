---
type: Creature
subtype: PC
date: 05-08-2026
campaign: Sands of Desolation
world: Astodan
summary: Tabaxi former Way of Shadow monk; returned as a Barbarian after death, then became smoke and transformed into the axe. Player
  Departed; not confirmed dead at departure.
status: Player Departed
attitude: Helpful
aliases:
- Wisabi Meowbi
tags: []
statusAsOf: '[[Anyone and Everyone]]'
player: Daniel
race: '[[Tabaxi]]'
class: '[[Barbarian]]'
subclass: null
level: 16
home: null
location: '[[Hallowed Bastion]]'
affiliations: []
relations: []
image: null
party: Material Plane
startingLevel: 16
---
# Wasabi Meowgi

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
> **Status:** `INPUT[inlineSelect(option(Active), option(Away), option(Departed), option(Retired), option(Missing), option(Presumed Dead), option(Dead), option(Player Departed), option(Unknown)):status]`
>
> **Home:** `=this.home`
>
> **Last Known Location:** `=this.location`
>
> **Aliases:** `INPUT[inlineList:aliases]`

## Description

Introduced as a bald [[Tabaxi]] monk, played by Daniel. Mason confirms the race, class and existing profile spelling; [[Way of Shadow]] is explicitly confirmed during the Shadow Arts discussion in [[Old Friends, New Allies|Old Friends, New Allies]] (Session 79). Level 16 is carried from the Material Plane party checkpoint, not an independently inspected sheet.

After his confirmed death in Session 83, he returns alive with red fur and visible veins of magic as a Barbarian, explicitly losing his Monk traits. This was a confirmed class change during his last observed living form; the class field now records **Barbarian** (owner-approved Stage 5 Pass 5), and the earlier Monk / Way of Shadow build is historical. Permanence, Barbarian subclass and exact post-rebirth sheet level unknown. The final transformation into the axe does not establish a continuing playable body.

## Background & History

His full early backstory is unknown. In S80 he privately recalled rescuing people from a burning boat and being pursued by a warlord; the warlord’s identity and exact circumstances remain unknown. During his confrontation with Grayson, he relates his distrust of powerful figures to past experiences. He dies following severe injuries in battle with [[Charles VII]], is restored by an unidentified Dark Six goddess of wrath and madness, and continues his assault on the Necropolis. At the next recap he is gone, having become smoke and transformed into the axe. Whether he remains conscious or could return is unknown.

## Personality & Motivations

Protects his companions and is deeply suspicious of those who abuse power. Refuses to flee the Butcher despite grievous wounds. Following divine rebirth, his anger is redirected toward Xerac by Grayson’s Modify Memory, not by a truthful discovery that Xerac caused their earlier confrontation.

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

- **[[Telephone with Emily (Missed Session)]] (Session 71):** Introduced after Jimminey’s banishment. Attacks a [[Manticore]] outside the castle; several adventurers join him in smoking an unspecified substance. No backstory or subclass feature established.

- **[[Old Friends, New Allies|Old Friends, New Allies]] (Session 79):** Befriends the cursed Hell Knight brothers and helps conceal them with [[Pass Without Trace]]. Communicates in Abyssal through monk ability; Way of Shadow subclass confirmed. Buys 12 arcane smokes and one tonic for **175 gp** with party assistance. Repeated use causes temporary exhaustion and wild effects; lasting mechanics unknown.

- **[[All's Well That Ends Well]] (Session 80):** Temporarily leaves the group after the well incident. Boofie retrieves him. Privately experiences a vision of his companions’ skulls and interprets it as a duty to protect them. Reports **6 arcane smokes** remaining.

- **[[Penny in the Air...]] (Session 81):** Disappears in a puff of smoke; Veldrin believes his goddess has taken him to a smoke deity. OOC: Daniel’s temporary absence.

- **[[The Penny Drops]] (Session 82):** Returns during the falling emergency and survives using Shadow Step. Uses an arcane smoke, rolls **69**, and Wiley records an unrevealed effect. No outcome is inferred.

- **[[Daniel's Last Session]] (Session 83):** Defeats Charles VII, confronts Grayson, dies of injuries and returns alive as a Barbarian. Grayson alters his recent memory; Weary lends him Thornwick’s axe.
- **[[Anyone and Everyone]] (Session 84):** Wiley confirms he is gone, not dead; becomes smoke and transforms into the axe. Daniel’s departure is recorded as **Player Departed** (owner confirmed).

## Additional Details


### Unique Abilities

**Historical build (OOC):** Joined Tabaxi Way of Shadow Monk at working level 16, confirmed Shadow Arts discussion S79. Pass Without Trace, Shadow Step (S82) and monk language communication evidenced. After S83 death, restored as a red-furred Barbarian, explicitly losing monk traits; Barbarian subclass and exact post-rebirth statistics unverified. Working level 16 remains the historical party checkpoint, not a verified level of the transformed form. S84 smoke/axe transformation and player departure do not prove a later death or conscious habitation.
- Arcane smoke effects seen: temporary at-will Call Lightning until long rest, moving Fog Cloud dispersed by exhalation, exhaustion (two levels in S79) and other temporary abilities. Do not infer ongoing features; S82 unrevealed 69 remains unrevealed.

### Inventory

- [[Campaigns/Sands of Desolation/Other/Arcane Smokes|Arcane Smokes]]: 12 purchased with tonic for **175 gp** in S79; six reported S80, additional use S82. Remaining quantity and tonic mechanics unknown.
- [[Campaigns/Sands of Desolation/Other/Axe of the Dwarven Lords|Axe of the Dwarven Lords]] borrowed S83; transformed form recovered by Grayson S84. Not Wasabi's current equipment.

> [!note]- Private experience and unresolved identity
> The goddess of wrath and madness belongs to the Dark Six. The Fury is a plausible identification but Mason is unsure; no confirmed proper name. No additional mechanical effects inferred.

**Former custody:** Borrowed [[Axe of the Dwarven Lords]] in Session 83; Grayson retrieves its transformed form in Session 84. *Source: A45–47; owner clarifications; [[Batch 25 - Reconstruction Record]].*

> [!warning]- Private and final-state boundaries
> S80 vision of the companions’ skulls motivated him to protect them; it is private and not a confirmed party-wide prophecy. S81 smoke-deity explanation is Veldrin’s belief, not proof of Wasabi’s whereabouts. His S83 experience of the Dark Six goddess is personal; no direct identification with the Fury or another deity. S83 Grayson’s Modify Memory directed his anger at Xerac, not a factual revelation. S84 transformation into the axe does not establish conscious habitation, reversibility or another death. Player Departed remains appropriate.
