---
type: Creature
subtype: PC
date: 11-20-2026
campaign: Sands of Desolation
world: Astodan
player: Ben
race: Custom Lineage
class: '[[Artificer]]'
level: 17
status: Active
statusAsOf: '[[Lich, Please]]'
home: null
location: '[[Hallowed Bastion]]'
affiliations: []
relations: []
aliases: []
summary: Returning Gunblade Artificer researching the Necropolis’s regenerative materials and infusion methods.
image: null
tags: []
party: Material Plane
subclass: '[[Campaigns/Sands of Desolation/Other/Gunblade Artificer|Gunblade (Homebrew)]]'
attitude: Helpful
startingLevel: 16
---
# Qhira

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
> **Class:** `=this.class` · `=this.subclass`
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



Qhira is a returning adventurer played by Ben. She is a Custom Lineage Artificer with the homebrew [[Campaigns/Sands of Desolation/Other/Gunblade Artificer|Gunblade Artificer]] subclass, confirmed by Ben on December 21, 2026. Her class in the earlier adventure remains unestablished. Her working level is **17** (since S88) with the Material Plane party.

## Background & History



Previously accompanied [[Diane]] and [[Weary]] on the adventure involving [[Warrick]]’s ritual (Mason’s confirmation); the exact earlier roster chronology is not yet established.

She participated in an earlier expedition to the Wastes and recognizes [[Herc'Kane]]’s magic in the Necropolis. This does not establish his presence.

## Personality & Motivations



Pursues a year-long experiment requiring something from the Necropolis, and seeks materials associated with the dark spires. She investigates the Necropolis’s self-repairing masonry, hoping to reproduce it for her work, including ammunition. Warns companions that an unidentified pursuer could kill those traveling with her, but declines to identify that person.

Continues prioritizing her year-long research but returns to assist her endangered companions.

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

- **[[Old Friends, New Allies|Old Friends, New Allies]] (Session 79):** Reunites with Diane and Weary in Sparrow and joins their expedition. Offers lodging through a mining clan near the wall and mountain.

- **[[All's Well That Ends Well]] (Session 80):** Seeks rare steel for the Dwarven Forge. Reinforces the border gate with a **tools check of 22**; overhears Veldrin’s parley and informs Diane.

- **[[Penny in the Air...]] (Session 81):** Oversees balloon construction, uses Flash of Genius and commands three tiny wooden servants.

- **[[The Penny Drops]] (Session 82):** Her attacks and those of her three servants end Weary’s hostile dragon form. Flies to safety.

- **[[The Scales Tip]] (Session 85):** Tests detached brick fragments, contains stunned Grayson in Resilient Sphere, recognizes Herc'Kane’s magical signature with a **History check of 26**, and obtains a stonemasonry book.

- **[[Mother's Wrath]]** — Recalls [[Herc'Kane]]’s apparent reality manipulation in S86; harvests roughly an ingot of containment metal and a section of a broken post. In **[[Dying for Pie]] (S87)**, the recording cuts out as the bridge gives way; Ben later confirms she escaped using *Fly* through her Wizzened Apparatus when a kraken-like creature apparently tried to swallow her. She reaches the forge and Great Pit and returns to help the arena group. Whether she entered the water and the exact creature identity are not established. In S88 shields Grayson, repositions Diane with Vortex Warp, and asks [[Everyone]] for the promised explanation of regenerative material. Advances to **level 17** with the Material Plane party.

- **[[Krack a Lackin]] (Session 89):** Learns why detached masonry does not regenerate. Attunes to the recovered [[Necrotic Infusion Hammer]] and retains its associated [[Necrotic Infusion Scroll]]. Forge activation erases part of the scroll. Proposes a necrotic weapon module; successful fabrication remains unconfirmed.
- **[[Experimental Gloryholes]] (Session 90):** Accompanies the group into the Level 4 laboratory.

- **[[Campaigns/Sands of Desolation/Session Journal/Lich, Please|Lich, Please]] (Session 91):** Uses servants and Spell-Storing Item to cast Invisibility on Diane and Veldrin, and supports the party with Flash of Genius and Sanctuary in the throne-room battle.

### Research and earlier history
Previously accompanied Diane and Weary on Warrick's ritual adventure and earlier Wastes expedition; no exact earlier roster or earlier class assumed. At S79 she rejoins at level 16 and describes roughly year-long research seeking rare steel for the Dwarven Forge. Lodging through a mining clan is not formal affiliation. An unidentified pursuer may threaten companions; no identity assigned.
- Herc'Kane's magic recognized S85; recalls defeating him in the pyramid and his army being banished into a merged lair, not proof he died or is physically present in the Necropolis. S86 recollection of reality manipulation is attributed testimony.
- S85 detached brick does not regenerate; S86 containment metal/ingot and broken post distinct from regenerative masonry. In S87 escapes the lake encounter using *Fly* through her Wizzened Apparatus (Ben’s retrospective account); see [[Dying for Pie]] and [[Reconstruction/Sands of Desolation/Production Supplemental Updates/2026-12-21 - Production Supplemental Update|December 21 Production supplemental update]].
- S89 regenerative mechanism ties to matching material and necrotic power; forge-use partially erases infusion scroll. No successful module confirmed. Three tiny wooden soldiers are character abilities, not separate NPCs or statblocks. The Gunblade subclass is now documented; equipped modules and the necrotic module’s creation and mechanics remain unestablished.

## Additional Details

### Unique Abilities

**Build (OOC):** Level 17 Artificer, homebrew Gunblade subclass; level 16 on return in S79, level 17 at S88. Custom Lineage; full player-supplied subclass reference: [[Campaigns/Sands of Desolation/Other/Gunblade Artificer|Gunblade Artificer]]. Modular Tinkering permits up to **3** installed modules; current selections unknown. Three tiny wooden soldiers are a demonstrated ability, not three independent NPC notes or established statblocks. Observed Resilient Sphere and Vortex Warp do not imply any additional class or resource limits.

### Inventory

**Inventory (S85):** Stonemasonry book, unread; obtained to research regenerative architecture. No confirmed death crystal fragments.

**S89 inventory:** [[Campaigns/Sands of Desolation/Other/Necrotic Infusion Hammer|Necrotic Infusion Hammer]] and [[Campaigns/Sands of Desolation/Other/Necrotic Infusion Scroll|Necrotic Infusion Scroll]]; official names unknown. Scroll has 15-charge capacity and regains 1d12 at dawn; forge use partially erased it and current charges unknown. Proposed weapon module is not confirmed equipment. Ben confirms he and Wiley have not yet established the module’s completion or exact infusion mechanics; he has not used it.

**S91 mechanics:** Observed Spell-Storing Item, servants, Flash of Genius and Sanctuary supplement the prior record; no new resource maximum or completed weapon module. Ben later confirms that Grayson received the two pieces of necrotic alloy in S89; subsequent use or custody unknown. *Source: [[Reconstruction/Sands of Desolation/Live Session Records/Session 91 - Reconstruction Record|Session 91 reconstruction record]].*

> [!note]- December 21, 2026 — supplemental player evidence (OOC)
> [[Reconstruction/Sands of Desolation/Sources/DM & Player Clarifications/2026-12-21 Ben - Supplemental Questions.txt|Ben’s December 21 responses]] confirms Custom Lineage, the Gunblade subclass features, her S87 aerial escape and Grayson’s S89 alloy receipt. See [[Reconstruction/Sands of Desolation/Production Supplemental Updates/2026-12-21 - Production Supplemental Update|December 21 Production supplemental update]].
