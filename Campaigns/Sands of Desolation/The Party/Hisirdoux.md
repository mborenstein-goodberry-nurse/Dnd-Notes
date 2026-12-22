---
type: Creature
subtype: PC
date: 04-14-2026
campaign: Sands of Desolation
world: Astodan
summary: Cloud Goliath Evocation Wizard; returned at the Necropolis and granted the Lucky feat.
status: Active
aliases: []
tags: []
attitude: Indifferent
alignment: null
statusAsOf: '[[Lich, Please]]'
player: Vanessa
race: Cloud Goliath
class: '[[Wizard]]'
subclass: '[[School of Evocation]]'
level: 17
home: null
location: '[[Hallowed Bastion]]'
affiliations: []
relations: []
image: null
party: Material Plane
startingLevel: 16
---
# Hisirdoux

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



Cloud Goliath Evocation Wizard, seven feet eight inches tall. Later evidence establishes she/her; earlier pronoun variation is historical transcription, not a new identity.

Cloud Goliath ancestry confirmed in Session 88; **Lucky** granted in Session 86. No additional ancestry traits or spell choices inferred.

## Background & History



Her family was murdered; she learned to value magic through her father. The killer and circumstances are not established.

## Personality & Motivations



Pursues magic.

Investigates arcane objects and experiments with the magically unusual food.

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



- **[[The Gay Clicker]] (Session 57):** Assigned to the Material Plane party at the formal split; all characters advance to **level 16**.

- **[[What the hell happened at Tangambalanga]] (Session 60):** Identifies herself as an Evocation Wizard. Finds the [[Ring of Screech]], a 3rd-level [[Spell Scroll]] of [[Fireball]], and a [[Trembling Tome]]; retains all three.

- **[[Battle for Weary's Keep]] (Session 61):** Retrieves the [[Green-Glowing Longsword]] and [[Cursed Skull]]. Suffers temporary ability-score reductions. The skull is cursed; its associated entity is in the manor, but damaging the skull will not harm it.

- **[[Hit the Ground Running]] (Session 68):** Attempts to prevent a Vindicator from searching the cart; fails the red-moon Wisdom save and experiences hallucinations and disadvantage on ability checks. Recovery not established by session end.

- **[[What Goes Up, Must Come Down]] (Session 70):** Enters the throne room during the fall as the battle with Biara continues.

- **[[Telephone with Emily (Missed Session)]] (Session 71):** Heads to the wizard’s tower during the queen’s feast; outcome of the visit not recorded.

- **[[Mother's Wrath]]** — Returns in S86, receives the [[Lucky]] feat, studies the shrine and identifies Anyone as a greater undead. S87 attendance unconfirmed. In S88 eats a croissant granting one free Slow with random targets, fights the beasts, and destroys the flaming skull with Shatter. Advances to **level 17** with the Material Plane party.

- **[[Experimental Gloryholes]] (Session 90):** Learns the Undercommon security incantation with Grayson’s assistance and crosses the disinfection chamber. Instruction applied to the passage only, not permanent Undercommon proficiency.

- **[[Campaigns/Sands of Desolation/Session Journal/Lich, Please|Lich, Please]] (Session 91):** Reads the advanced Undercommon door runes without Grayson’s assistance and bypasses locks with **[[Arcana]] 31 and 25**. Casts Shatter at ninth level in the throne-room fight. Exact breadth of permanent Undercommon proficiency beyond the demonstrated reading remains unverified.

### Discovery and return
- S60 Ring of Screech amplifies voice; not proof of additional effects. Speaks with the dead orc during the Keep investigation. S61 green-glowing longsword and cursed skull associated with an entity in the manor; its identity and final custody unclear. Ability score reductions observed, precise source/duration/restoration unconfirmed. This skull is not Grayson’s removable skull.
- S68 guard encounter and temporary red-moon hallucination; S70 returns to the throne-room encounter and S71 goes to wizard’s tower. No definite absence or individual action for every intervening session.
- S86 return, Lucky feat and shrine scales; S88 destroys flaming skull with Shatter. Pastry benefit grants one free Slow with random targets, no permanent spell change. S90 Undercommon inscription learned for the chamber, not permanent language proficiency.

## Additional Details


### Unique Abilities

**Build (OOC):** Level 17 Cloud Goliath Evocation Wizard (S88); level 16 at S57. [[Lucky]] feat granted on return in S86. Cloud Goliath is the established ancestry, not a Giant class.
- S88 pastry: one free Slow with random targets; no permanent addition to spell repertoire established.
- S90 Undercommon incantation learned for the specific passage. S91 demonstrates independent reading and rewriting of advanced Undercommon runes; exact breadth of language proficiency remains unverified.
- Prior ability score reductions remain historical; exact values, duration and recovery unverified.

### Inventory

- [[Campaigns/Sands of Desolation/Other/Ring of Screech|Ring of Screech]]; **3rd-level [[Spell Scroll]] of [[Fireball]]**; [[Campaigns/Sands of Desolation/Other/Trembling Tome|Trembling Tome]] (Session 60).

- [[Campaigns/Sands of Desolation/Other/Green-Glowing Longsword|Green-Glowing Longsword]] (Session 61); [[Campaigns/Sands of Desolation/Other/Cursed Skull|Cursed Skull]] retrieved, final custody unconfirmed in Session 62.

> [!note]- Historical character metadata (OOC)
> Earlier alignment field: **Chaotic Neutral**. Unverified legacy classification, not a current confirmed alignment.
