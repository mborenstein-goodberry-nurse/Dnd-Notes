---
type: Creature
subtype: PC
date: 03-31-2026
campaign: Sands of Desolation
world: Astodan
summary: Shadar-Kai Divine Soul sorcerer exiled from Ember’s Rest; bears the Fox’s curse, serves Godric Griffith and has reunited
  with his sister Tessa.
status: Active
aliases:
- Wynn
- Wynn Vozen
tags: []
alignment: null
attitude: Friendly
statusAsOf: '[[Quicky Licky Thornwicky]]'
player: Zach
race: '[[Shadar-Kai]]'
class: '[[Sorcerer]]'
subclass: '[[Divine Soul]]'
level: 17
home: '[[Ember''s Rest]]'
location: '[[Shadowfell (Astodan)]]'
affiliations: []
relations:
- person: '[[Godric Griffith]]'
  type: Divine patron
  certainty: Confirmed
- person: '[[Tessa]]'
  type: Sister
  certainty: Confirmed (Session 67)
- person: '[[Chalar-Nali]]'
  type: Leader of ancestral settlement; oversaw banishment
  certainty: Confirmed (Session 67)
- person: '[[Worlds/Astodan/People/Raven Queen|Raven Queen]]'
  type: Former sovereign who banished Wynn
  certainty: Wynn’s S57 testimony
- person: '[[Worlds/Astodan/People/The Fox|The Fox]]'
  type: Adversary; source of fox-head curse
  certainty: Wynn testimony S57; Frail examination S65
image: null
startingLevel: 14
party: Shadowfell
---
# Wynn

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

Wynn Vozen is a [[Shadar-Kai]] wanderer between realms and a [[Divine Soul]] sorcerer. He has pale skin, fair mid-length hair, a vest over a white shirt, a loose tie and a cane. His arm tattoo reads “never bend nor break.” His healing magic appears green and necrotic-like.

A full fox-head brand, separate from his Barrier Tattoo, emits necrotic energy and reacts painfully to the Fox's coins. Wynn says [[The Fox]] branded him in disguise to sever his divine light; [[Frail Grim]] confirms that the brand is a curse. Its exact mechanics and possible cure are unknown. He names [[Godric Griffith]] as his patron.

## Background & History

Wynn comes from [[Ember's Rest]], an outlying village in the [[Shadowfell (Astodan)|Shadowfell]] where the light resembles persistent amber twilight. He says the [[Raven Queen]] banished him without explaining why, and his parents were unaware of his banishment at the time. His sister [[Tessa]] survives the destruction of Ember’s Rest with her left arm missing; his parents are presumed dead, but their remains were not recovered. Frail Grim places the Fox's takeover shortly after his exile, approximately one year before the expedition, and suggests that he may have had a purpose on the Material Plane. The chronology and connection remain uncertain.

[[Chalar-Nali]], leader of Ember’s Rest and member of the Raven Queen’s guard, oversaw his banishment. She tells him it arose from pain rather than punishment, but does not explain its underlying cause. His absence from the family portrait remains unexplained.

## Personality & Motivations

Wynn seeks to understand his exile and curse. He has reunited with Tessa, but leaves her with Chalar-Nali and the survivors while the expedition proceeds toward the spires. He is familiar with the dangers around his home and warns his companions against entering the Shadowfell forest. He helps his companions through healing and protective magic. His broader personal aims and the reason for his banishment remain unresolved.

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



- **[[The Whole Burrito]] (Session 49):** Joins the party at [[Yomen's Rest]] as a wanderer between realms. Visits Renline, seeks an apothecary and goes to [[Drinkie Pad]] with [[Diane]] and [[Weary]]. Meets [[Worlds/Astodan/People/Pong Lenis|Pong Lenis]] and hears of [[Cascade]].

- **[[Code Names for Gay Sex]] (Session 50):** Helps Diane contain the burning cart, obtains a wanted poster depicting Jonks’s mask and heals Weary. A surge permanently reduces a Strength modifier by two; player considers Wynn the probable recipient, not confirmed.

- **[[Campaigns/Sands of Desolation/Session Journal/Pong Lenis|Pong Lenis]] (Session 51):** Identifies himself as a Divine Soul sorcerer and recognizes that the [[Rejuvenation Engine]] appears hungry; helps the party investigate its feeding behavior.

- **[[Lore Galore]] (Session 52):** Feels discomfort upon inspecting the [[The Fox's Cursed Coins]] in Zorth’s shop and tries unsuccessfully to persuade Weary to relinquish them. Draws the fox-head symbol for [[Narci]] and identifies [[The Fox]] as the entity that banished him here. Its reasons and the means of returning home remain unknown. Learns of [[Sylas]]’s historical work as an armorer and mechanic for [[Arcana Unleashed]]; the next session’s recap explicitly distinguishes this as new information for Wynn rather than for the entire party.

- **[[Let us Battle!]] (Session 53):** Casts Sunburst against enemy forces and siege towers.

- **[[The Battle Rages On]] (Session 54):** Heals [[Soren]], briefly turns into a rabbit, then participates in the east-gate defense.

- **[[Bring Back Bang!]] (Session 55):** Receives Godric’s Blessing; effects and duration unknown to the party. Player attendance is uncertain, but character involvement is recorded.

- **[[Thornwick Fingered Gideon... TO DEATH!!!]] (Session 56):** Likely present at the final battle (DM recollection); individual actions unknown.

- **[[The Gay Clicker]] (Session 57):** Assigned to the Shadowfell party at the formal split; all characters advance to **level 16**.

- **[[The Gay Clicker]] (Session 57):** The planar merger lifts a restriction on discussing his past. Says the Fox rules the Shadowfell, the Raven Queen has lost control, and the disguised Fox branded him to sever his divine light. Banished by the Raven Queen, reason unknown; family whereabouts unknown. The Fox’s coins cause the brand pain. Names [[Godric Griffith]] as patron. His suspicion of an undead army is not verified.

- **[[We Go Under Mourn]] (Session 63):** Reveals parents did not know of his banishment; home is an unnamed village with amber twilight. Fox-head brand emits necrotic magic, separate from his Barrier Tattoo.

- **[[Castlevania]] (Session 65):** Frail confirms the fox-head brand is a curse; reports the Fox’s takeover followed Wynn’s banishment roughly a year earlier. Wynn likely casts Greater Restoration on Jonks and Aldren.

- **[[Rest in Embers]] (Session 67):** Returns to [[Ember's Rest]], rescues Tessa from rubble and heals her; their parents are presumed dead. Learns Chalar-Nali’s account of the exile and the spires; departs with the expedition.

- **[[Quicky Licky Thornwicky]] (Session 78):** Shadowfell party advancement to **Level 17** is confirmed in the opening recap (exact award timing unverified). Receives the Quicky Licky blessing and shared telepathic link.

### Exile and family continuity
S52 attributed his banishment to the Fox; S57 lifted restriction allows him to explain Raven Queen banished him after the disguised Fox branded him to sever divine light. S63 brand separate from Barrier Tattoo; S65 Frail confirms curse and reports takeover began shortly after exile, approximately one year before the expedition; exact chronology and motives unresolved. Char's S67 account attributes banishment to pain rather than punishment, not a full explanation; family portrait omits him. His parents did not know at time of exile; both presumed dead after Ember’s Rest destruction, no remains identified. Tessa rescued with left arm missing and wounds closed by healing, no full restoration or confirmed permanent injury; stays with Char.
- Research through Templars and Arbiters of Reason yielded little; no formal membership. Godric's Blessing S55 remains without confirmed effects/duration. Divine magic via Godric does not verify ascension or physical location.
- S76 Wynn attempts resurrection of unidentified battlefield leader, Jonks counters; no successful resurrection. S78 Raven Queen-associated blink and Vortex Warp extraction of Thornwick/Waffles, protective and healing magic; Quicky Licky Haste until end of day and limited thought link temporary. Raven Queen-related blink does not equal renewed devotion. S50 reduction in Strength modifier not conclusively his, keep attribution uncertain.

## Additional Details


### Unique Abilities

**Build (OOC):** Level 17 Shadar-Kai Divine Soul Sorcerer (S78 recap); starting level 14 inferred, exact award timing uncertain. Green necrotic-looking healing is visual manifestation, not a universal necrotic damage type. Barrier Tattoo is separate from the Fox-head curse/brand; the coins provoke pain but exact rules remain unknown. Godric's Blessing (S55) and Raven Queen-associated blink are evidenced, not a full rules specification. S78 Quicky Licky Haste and limited thought link were temporary.

### Inventory

> [!warning]- Reconstruction provenance (OOC)
> Class/subclass explicitly recorded in the later original journal *Pong Lenis* (November 14, 2025; canonical Session 51); metadata only, not earlier in-character knowledge. Working starting level 14 inferred from party progression. The placeholder’s earlier “banished” summary is not established at introduction; Wynn explicitly identifies the Fox as the entity that banished him in Session 52. Further circumstances remain unknown.

> [!warning]- Stage 2 — restricted supplemental evidence
> Emily’s July 9, 2026 notes for [[Skull and Bones]] record Wynn attempting to resurrect a leader found at the ancient battlefield; Jonks countered the attempt. No successful restoration or leader identification is established.

> [!note]- Historical character metadata (OOC)
> Earlier alignment field: **Neutral**. Unverified legacy classification, not a current confirmed alignment.

**Ability and equipment continuity:** Barrier Tattoo distinct from full fox-head brand emitting necrotic magic and reacting painfully to Fox coins. Green necrotic-like healing is an appearance, not uniform damage type. Curse confirmed, not same mechanics as Waffles. Sorcerer (Divine Soul) level 17, starting 14 inferred.
