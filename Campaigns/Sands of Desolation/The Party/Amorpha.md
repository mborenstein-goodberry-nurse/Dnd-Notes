---
type: Creature
subtype: PC
date: 04-20-2026
campaign: Sands of Desolation
world: Astodan
summary: Hobgoblin pickpocket who joined the party in Anvil's Flame during Session 11.
status: Player Departed
aliases: []
tags: []
attitude: Friendly
statusAsOf: '[[Campaigns/Sands of Desolation/Session Journal/Away to the Caldera!|Away to the Caldera!]]'
player: Alondra
race: '[[Hobgoblin]]'
class: null
subclass: null
level: 13
startingLevel: 12
home: null
location: '[[Worlds/Astodan/Places/Luciferian Caldera|Luciferian Caldera]]'
affiliations: []
relations:
- person: '[[Worlds/Astodan/People/Graves Hellborne|Graves Hellborne]]'
  type: Recognized him as her dream visitor
  certainty: S15 personal recognition; motive and wider knowledge unknown
image: '[[z_Assets/Sands of Desolation/Amorpha.jpg]]'
---
# Amorpha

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
>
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

**Level history (OOC):** Starting level 12 (Session 11); current/final level 13 at the Session 37 reconstruction checkpoint, based on shared party progression. Level 12 is documented by Session 11; exact timing relative to her introduction is not known. Continued participation at Session 37 is not independently verified. Player departure was reported by Mason on December 12, 2026; the exact departure session and in-world fate are unknown. Last probable individual appearance: Session 21; Session 22 lists her in the roster without an independently confirmed action. Last confirmed individual action is S20. Previous status reference: [[Campaigns/Sands of Desolation/Session Journal/A Mound of Flesh|A Mound of Flesh]].

Amorpha is a **hobgoblin** who joined the company in [[Worlds/Astodan/Places/Anvil's Flame|Anvil's Flame]]. She presented herself as an opportunistic pickpocket, stealing several companions' coin purses shortly after arriving. Her precise age, clothing, distinctive features, and fighting style have not been reliably established; the earlier records do not support a more detailed physical portrait.

## Background & History

The party first met Amorpha in [[Campaigns/Sands of Desolation/Session Journal/Amorphous Dreams|Session 11]], when she came out of a shop in Anvil's Flame and immediately made her light-fingered habits apparent. She later returned several missing guild rings during the Mechanical Wonders' investigation. Her unsettling dreams involved a self-proclaimed "king of the desert" and warnings about people looking for her. By [[Campaigns/Sands of Desolation/Session Journal/The Session of Surge|Session 15]], she recognized [[Worlds/Astodan/People/Graves Hellborne|Graves Hellborne]] as the man from those dreams, though his reasons for visiting her remain unknown.

## Personality & Motivations

Amorpha's actions establish a **bold, opportunistic approach to theft**, including taking risks that create friction with otherwise friendly people. During her travels with the company, she tried to understand the dreams and the threatening figure connected to them. At [[Campaigns/Sands of Desolation/Session Journal/Travel & Lore for Weary|Narci's grove]], she heard warnings about whom she chooses to steal from and about the meaning of her dreams. The sources do **not** establish her ultimate goal, her moral code, or whether she intends to give up stealing; those should remain open rather than be inferred from the jokes at the table.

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

- **[[Amorphous Dreams|Session 11]]:** Introduced as a hobgoblin pickpocket in [[Anvil's Flame]] and joined the adventuring company. During a dream, she met a scarred, pirate-like figure calling himself the King of the Desert; his true identity was unknown to Amorpha at that time; she later recognizes Graves in Session 15.
- **[[We Meet the Fox|Session 12]]:** Was suspected during an investigation into five stolen guild rings. Three rings were recovered; do not assign the remaining theft to her. During a night watch she saw another apparent vision of the pirate-like figure rather than a confirmed physical visitor.
- **Historical mystery as of Session 12:** [[Who Is Amorpha's Dream Visitor|Who is Amorpha's pirate-like visitor?]] The appearances were not identified at that checkpoint; Session 15 establishes recognition of Graves, not his intentions.
- **Player attribution:** Alondra, confirmed by the player during Batch 4 reconstruction. Incidental address as “Hayley/Haley” in recordings is treated as an out-of-character table-name mix-up, **not a canonical character alias**.

- **[[Campaigns/Sands of Desolation/Session Journal/The Session of Surge|Session 15]]:** Reencountered the pirate-like figure from her earlier dream. The DM confirmed that she **recognized [[Worlds/Astodan/People/Graves Hellborne|Graves Hellborne]]**, the Pirate King, as that visitor. His intentions remain unknown. This is **Amorpha's** discovery; do not assume the full party received the information.
- **[[Campaigns/Sands of Desolation/Session Journal/The Session of Surge|Session 15]]:** The reconstructed exchange and player recollection support Amorpha as the thief who took Joey's **Brutalizers necklace**. Graves estimated its value at **50–100 gp**. Original written notes call the thief "Alana"; preserve that discrepancy as provenance, not a new character.

- **[[Campaigns/Sands of Desolation/Session Journal/Travel & Lore for Weary|Travel & Lore for Weary]] (Session 19):** Received [[Worlds/Astodan/People/Narci|Narci]]'s counsel concerning unsettling dreams and risks of theft.
- **[[Campaigns/Sands of Desolation/Session Journal/Into the Fiery Butthole|Into the Fiery Butthole]] (Session 20):** Took refuge in [[Campaigns/Sands of Desolation/The Party/Jonks|Jonks]]'s *[[The Wanderer's Guide to the Multiverse/Spells/Rope Trick|Rope Trick]]* during the struggle over the sword.
- **[[Campaigns/Sands of Desolation/Session Journal/A Mound of Flesh|A Mound of Flesh]] (Session 21):** Probably the person whom Zach called "Haley" in shorthand, who struck [[Campaigns/Sands of Desolation/The Party/Linus Lightfoot|Linus Lightfoot]] and later stabbed Jonks to interrupt the sword's hold. **Probable attribution only**; do not treat Haley as a character alias or establish motives.

- **[[Campaigns/Sands of Desolation/Session Journal/Away to the Caldera!|Away to the Caldera!]] (Session 22):** Listed with the company; no independent action established. The later S24 evidence explicitly notes possible continuity without individual identification.

**Personal connections:** [[Worlds/Astodan/People/Graves Hellborne|Graves Hellborne]] is the dream visitor she recognized (personal discovery, not presumed public). [[Worlds/Astodan/People/Joey|Joey]] was the victim of her necklace theft; [[Worlds/Astodan/People/Narci|Narci]] gave counsel and Arthur encouraged her to reconsider stealing. No permanent friendship, guild membership or dream motive is inferred. Last known region Luciferian Caldera, not confirmed current whereabouts.

## Additional Details


### Unique Abilities

**Historical build (OOC):** Hobgoblin, joining working level 12 and final working 13 under the approved party progression, not an inspected individual sheet. Demonstrated sleight of hand and theft do not establish a Rogue class, subclass or specific class feature. S15 dream recognition is personal evidence, not an established spell or patron feature.

### Inventory

- S12 returned three missing guild rings; no confirmed possession of the other two.
- S15 stole Joey's Brutalizers necklace (estimated **50–100 gp** by Graves); exact magical properties and subsequent custody unverified. Do not create an item record or assign further theft.
