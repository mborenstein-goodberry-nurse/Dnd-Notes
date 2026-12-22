---
type: Creature
subtype: PC
date: 11-20-2026
campaign: Sands of Desolation
world: Astodan
player: Emily
race: '[[The Wanderer''s Guide to the Multiverse/Races/Autognome|Autognome]]'
class: '[[The Wanderer''s Guide to the Multiverse/Classes/Rogue/Rogue|Rogue]]'
subclass: '[[The Wanderer''s Guide to the Multiverse/Classes/Rogue/Thief|Thief]]'
level: 13
startingLevel: 13
status: Presumed Dead
attitude: Helpful
statusAsOf: '[[Campaigns/Sands of Desolation/Session Journal/A Whole Thang|A Whole Thang]]'
home: null
location: Route from Infinite Mausoleum toward Sirvana (exact site unknown)
affiliations: []
relations: []
aliases: []
summary: Small, one-eyed soul-bound metallic PC played by Emily; presumed dead after being seized and dragged away.
image: null
tags: []
alignment: Chaotic Neutral
---
# Mirage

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

**Level history (OOC):** Starting level 13 (Session 28); current/final level 13 at the Session 37 reconstruction checkpoint, based on shared party progression. Presumed dead in Session 34; no later advancement assigned.

An unusually small, one-eyed metallic being encountered at [[Worlds/Astodan/People/Zorth|Zorth]]'s shop in a settlement near [[Worlds/Astodan/Places/Infinite Mausoleum|Infinite Mausoleum]]. It can alter its size and says a soul is bound within its body. Its race is **Autognome**, confirmed out of character by Emily. Emily also confirms that Mirage is a **[[The Wanderer's Guide to the Multiverse/Classes/Rogue/Rogue|Rogue]] ([[The Wanderer's Guide to the Multiverse/Classes/Rogue/Thief|Thief]])**. Individual sheet level, origin and soul-binding mechanics remain unconfirmed.

## Background & History

Mirage's personal history before the first appearance is unknown. It claims to have a soul bound within the metallic body and has no established explanation of how that came about.

## Personality & Motivations

Mirage sought magical treasure and ordinary living experiences, including eating pie. She collaborated with Owlbear on the entrance puzzle and intervened to protect him during Jonks’s confrontation. Her further personal goals and the circumstances behind her departure from her former work remain unknown.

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

- **[[Campaigns/Sands of Desolation/Session Journal/To the Infinidungeon!|To the Infinidungeon!]] (Session 28):** Introduced at the magic shop, asks to accompany the company to the [[Worlds/Astodan/Places/Infinite Mausoleum|mausoleum]], is temporarily nicknamed **Dan** by a [[Campaigns/Sands of Desolation/Other/Ring of Spelling|Ring of Spelling]] alteration of [[The Wanderer's Guide to the Multiverse/Spells/Banishment|Banishment]] (not a lasting name or identity change), and helps solve the entrance puzzle according to Zach's notes.


- **[[Campaigns/Sands of Desolation/Session Journal/Infinidungeon Explorers|Infinidungeon Explorers]] (Session 29):** Severed heads of the [[The Wanderer's Guide to the Multiverse/Bestiary/Dracohydra|Dracohydra]].
- **[[Campaigns/Sands of Desolation/Session Journal/A Fucking Hydra of all Things...|A Fucking Hydra of all Things...]] (Session 30):** Intervened in the conflict with [[Campaigns/Sands of Desolation/The Party/Jonks|Jonks]], swallowed him (possibly an ability), and drew Balance, changing from Lawful Neutral to Chaotic Neutral.
- **[[Campaigns/Sands of Desolation/Session Journal/We Be Fishing|We Be Fishing]] (Session 31):** Fought the [[The Wanderer's Guide to the Multiverse/Bestiary/Aboleth|Aboleth]] and killed the [[The Wanderer's Guide to the Multiverse/Bestiary/Mummy Lord|Mummy Lord]] with Sneak Attack.
- **[[Campaigns/Sands of Desolation/Session Journal/A Rest Before Battle|A Rest Before Battle]] (Session 32):** Questions arose about her connection to Modrons and a collective mind. Used [[The Wanderer's Guide to the Multiverse/Spells/Mending|Mending]] on [[Worlds/Astodan/People/The Curator|the Curator]], reducing apparent corruption and prompting a reboot. Later evidence (S33) established that the Curator staged the corruption as a test, not proof of shared Modron affiliation; Mirage’s understanding at S32 remains distinct.

- **[[Campaigns/Sands of Desolation/Session Journal/A Whole Thang|A Whole Thang]] (Session 34):** Seized from outside the cart, struck and dragged away by an unidentified attacker; belongings recovered. Presumed dead, not confirmed dead.

**Last known whereabouts:** Traveling from the Infinite Mausoleum toward Sirvana before the party crossed into Sirvana proper. Owlbear’s symbolic burial in S34 had no body to bury. S51 examination of the separate resin/nose evidence did not resolve either disappearance. [[The Disappearance of Mirage and Jingles]] remains open; neither destruction of her body nor fate of the bound soul is confirmed.

## Additional Details

### Unique Abilities

**Historical build (OOC):** Level 13 working checkpoint; Autognome Thief Rogue, player-confirmed. Demonstrated size alteration, Sneak Attack (S31), Mending (S32) and apparent swallowing of Jonks (S30; mechanism unknown). Soul-binding is described but not mechanically explained. S28 nickname alteration via Ring of Spelling was temporary, not a racial trait or new identity. Balance card changed alignment Lawful Neutral to Chaotic Neutral S30 (DM-confirmed, already recorded). No presumed Modron traits or permanent spell repertoire.

### Inventory

Belongings recovered after S34 disappearance; details and subsequent custody not established.

> [!warning]- OOC / source boundaries
> Confirmed PC played by Emily while temporarily stepping away from Arthur/Damien/Soren; **not** a replacement due to Arthur's death or retirement. Soul-binding is described in the recording but the underlying magical mechanics are unknown. First observed in [[Campaigns/Sands of Desolation/Session Journal/To the Infinidungeon!|To the Infinidungeon!]].
> Emily’s November 27, 2026 clarification: Mirage was not a Modron, but worked for them. The circumstances of separation and possible pursuit remain mysteries to the party; do not backdate this player-only fact.
> Emily confirmed Mirage is an Autognome (November 30, 2026). Wiley previously described her class as “you think a rogue”; Emily subsequently confirmed Rogue (Thief) on December 7, 2026. The earlier tentative identification is superseded by her player’s confirmation. These retrospective clarifications do not establish when the party learned her race or class.

> [!note]- Alignment clarification (OOC)
> Wiley explicitly confirmed the S30 Balance card changed Mirage from Lawful Neutral to Chaotic Neutral. See [[Campaigns/Sands of Desolation/Session Journal/A Fucking Hydra of all Things...|A Fucking Hydra of all Things...]] and the Batch 10 reconstruction record. Retain Chaotic Neutral; no later change established.
