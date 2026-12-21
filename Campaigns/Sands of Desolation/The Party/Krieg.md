---
type: Creature
subtype: PC
date: 04-20-2026
campaign: Sands of Desolation
world: Astodan
summary: Former player-controlled tiefling; an imp/sidekick transformation marks his departure from active play.
status: Player Departed
aliases: []
tags: []
attitude: Unknown
alignment: Unknown
statusAsOf: '[[Campaigns/Sands of Desolation/Session Journal/Isabelle 2, Electric Boogaloo|Isabelle 2, Electric Boogaloo]]'
player: Alex
race: '[[Tiefling]]'
class: Unknown
subclass: null
level: 9
startingLevel: 9
home: null
location: '[[Worlds/Astodan/Places/Anvil''s Flame|Anvil’s Flame]]'
affiliations: []
relations: []
image: null
---
# Krieg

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

**Level history (OOC):** Starting level 9 (Session 4); current/final level 9 at the Session 37 reconstruction checkpoint, based on shared party progression. Last definite individual appearance as the tiefling PC Session 4; Session 6 attendance only probable. Transformation recapped in Session 10; imp form accompanies the company in Session 11. Level 11 or 12 at player departure is possible; retain conservative 9 pending confirmation.



Known as **Krieg**, expressly compared at the table to the spelling in *Blitzkrieg*. The initial description is of a tiefling who carries himself with confidence despite seeming unsure what is going on. The exact appearance and abilities are not reliably established.

## Background & History

Introduced with [[Campaigns/Sands of Desolation/The Party/Grayson|Grayson]] and [[Campaigns/Sands of Desolation/The Party/Cain|Cain]] when [[Worlds/Astodan/People/Xerac|Xerac]] gave the party responsibility for the newcomers. An alternate OOC nickname was mentioned but its spelling and in-world status are unestablished. By Session 10 he had become an imp/sidekick, the in-world explanation for Alex leaving active play; in Session 11 he still accompanied the company. The permanence and mechanics of this transformation are unknown.

## Personality & Motivations

His introduction presents a confident tiefling despite uncertainty about his circumstances. No lasting personal goal or additional allegiance is established.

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

- **Session 4:** Introduced to the company by [[Worlds/Astodan/People/Xerac|Xerac]] at the [[Worlds/Astodan/Places/Hallowed Bastion|Hallowed Bastion]]; joined the journey to [[Tower of Icarus|Tower of Icarus]].
- **Sessions 5–6:** Listed with the party during the Towers expedition, but the recordings do not independently establish Krieg's attendance at the Gideon battle or during the later cave camp. His last confirmed individual appearance remains Session 4.

- The opening recap to [[Isabelle 2, Electric Boogaloo|Session 10]] says Krieg became an **imp/sidekick**. The user recalls this as the in-world explanation for player Alex leaving the campaign. The exact timing may have been late Session 9; there is no direct Session 10 recording.
- Keep **`subtype: PC` and `player: Alex`** to preserve historical identity. `Player Departed` records Alex’s departure from active play, **not** a confirmed departure from the fictional party. The historical tiefling race remains documented; the scope/permanence of the imp transformation was not established.

- **[[Campaigns/Sands of Desolation/Session Journal/Amorphous Dreams|Amorphous Dreams]] (Session 11):** Continues with the company as a small imp companion in Anvil’s Flame. Last documented in-world appearance; the Session 10 recap remains the transformation/player-departure checkpoint. No subsequent in-world appearance or separate companion identity is established. S91 supplemental testimony is recorded separately below.

## Additional Details


### Unique Abilities

**Historical build (OOC):** Tiefling, working level 9 at last supported active PC checkpoint (S4); class unknown. Later level 11–12 is possible but unverified. S10 recap establishes transformation to an imp/sidekick and S11 companion appearance. Keep the same historical PC identity; no presumed Imp statblock, independent companion note, reversible transformation or later advancement.

### Inventory

Individual gear, sidekick progression and later custody unknown.

> [!note]- Legacy alignment (OOC)
> Prior recorded alignment: **Unaligned**. Independent confirmation was not located in the in-scope evidence review; current alignment metadata is Unknown. The prior value is retained here for provenance, not established canon.

> [!warning]- Session 91 — whereabouts after the casino’s collapse (OOC)
> Wiley clarifies Krieg is not alive in Astodan at present, but is not necessarily permanently dead. He has returned to the Abyss (corrected from Hell). No verified current form, exact location or means of return; Player Departed status remains unchanged.
>
> *Source: [[Reconstruction/Sands of Desolation/Live Session Records/Session 91 - Reconstruction Record|Session 91 reconstruction record]].*
