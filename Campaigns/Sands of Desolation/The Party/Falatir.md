---
type: Creature
subtype: PC
date: 04-20-2026
campaign: Sands of Desolation
world: Astodan
summary: Falatir sought shards connected to his lost wife Isabelle, accepted dangerous bargains, and vanished after an apparent
  sacrifice in Session 9; presumed dead, but his fate is unverified.
status: Presumed Dead
aliases:
- Fal
tags: []
attitude: Mixed
alignment: Unknown
statusAsOf: '[[Campaigns/Sands of Desolation/Session Journal/Falatir''s Sacrifice|Falatir''s Sacrifice]]'
player: Ben
race: Custom Lineage
class:
- '[[Sorcerer]]'
- '[[Warlock]]'
- '[[Cleric]]'
subclass:
- '[[Shadow Magic]]'
- '[[Hexblade Warlock]]'
- '[[Grave Domain]]'
level: 11
startingLevel: 9
home: null
location: '[[Worlds/Astodan/Places/Dwarven Forge|Dwarven Forge region]]'
affiliations: []
relations:
- person: '[[Isabelle]]'
  type: Wife; Falatir sought to restore her after her death
  certainty: Confirmed
- person: '[[Xerac]]'
  type: Holds Falatir's posthumous soul-service contract
  certainty: Confirmed
image: '[[Falatir - Ben Full Body Reference.png]]'
---
# Falatir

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

**Level history (OOC):** Starting level 9 (Session 1); working final adventuring level 11 at the Session 37 reconstruction checkpoint, based on shared party progression. Last supported party level at disappearance in Session 9; level 12 timing remains uncertain.

Falatir, also called **Fal**, was one of the original members of the Sands of Desolation adventuring company and a character played by Ben. He carried a private purpose throughout the party's early journey: finding the woman he had lost. Ben retrospectively confirms **Sorcerer 10 / Warlock 1 / Cleric 2**. The level-13 sheet supplied by Ben on December 21 confirms Custom Lineage, Shadow Magic Sorcerer, Hexblade Warlock and Grave Domain Cleric. The level timing remains distinct from the level-11 disappearance-era checkpoint. See [[Reconstruction/Sands of Desolation/Sources/DM & Player Clarifications/2026-12-21 Falatir - Character Sheet (Level 13).pdf|Falatir’s level-13 character sheet]]. The supplied reference art depicts a pale, white-haired figure with dark armor and green spectral motifs; Ben prefers the full-body image and notes the crown may be omitted. The artwork is an appearance reference, not proof of race or equipment.

## Background & History

Falatir's wife, [[Campaigns/Sands of Desolation/The Party/Isabelle|Isabelle]], had died before the events of the campaign. As the player later recalled, Falatir was seeking **fragments of her soul** in the hope of restoring her. Ben also recalls that Isabelle’s rise to power was connected to Falatir’s attraction to her; his precise political office, title and House Veldrama membership are unestablished. At the campaign's outset, his companions knew only that he was searching for a pale, white-haired woman; his personal history and the role of the fragments were not fully explained to them.

His search led him into dangerous bargains. In the [[Worlds/Astodan/Places/Hallowed Bastion|Hallowed Bastion]], he accepted a shard from [[Worlds/Astodan/People/Xerac|Xerac]] in exchange for the lich's claim to Falatir's soul and service **after his death**. The shard interacted with a card Falatir already carried, producing another card showing the same woman. He was also visited privately by [[Worlds/Astodan/People/The Fox|the Fox]], who appeared familiar with his search and warned that more difficult choices lay ahead.

In [[Campaigns/Sands of Desolation/Session Journal/Falatir's Sacrifice|Falatir's Sacrifice]], Falatir disappeared from the company following an apparently self-sacrificial act involving demonic minotaurs. The player's retrospective understanding is that **he gave up his life in Isabelle's place**. Isabelle subsequently joined the party, but no reliable account conclusively establishes Falatir's final physical or spiritual state. As of the last documented events, he is therefore **Presumed Dead**, not confirmed Dead. His last observed whereabouts were in the Dwarven Forge region; the precise site and what followed are unknown.

## Personality & Motivations

- **Devotion to Isabelle:** Reuniting with his lost wife drove his personal quest. He continued pursuing the soul fragments despite warnings and mounting danger.
- **Willingness to pay a personal cost:** He signed Xerac's posthumous service contract to obtain a shard and later made an apparently self-sacrificial choice tied to Isabelle's return.
- **Guarded about his search:** He revealed portions of his goal gradually. The concealed coin and the confrontation over his wedding ring strained his companions' trust, although the records do not establish every reason for his secrecy.
- **Uncertain loyalties and obligations:** His documented ties to Xerac and the Fox complicate his story; neither entity's complete intentions or control over his fate are confirmed.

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


- **[[Campaigns/Sands of Desolation/Session Journal/It Begins...|It Begins...]] (Session 1):** Introduced as an original companion searching for a **pale, white-haired woman** important to him. An unidentified shadowy figure seemed familiar to Falatir; neither its identity nor its connection to his search was established.
- **[[Campaigns/Sands of Desolation/Session Journal/On Death's Door|On Death's Door]] (Session 2):** At the Hallowed Bastion necropolis, Falatir felt a strange familiarity with, or pull toward, the site. No explanation was established.
- **[[Campaigns/Sands of Desolation/Session Journal/We Give a Celestial a Piss Kink|We Give a Celestial a Piss Kink]] (Session 4):** Recognized a needed shard worn by [[Worlds/Astodan/People/Xerac|Xerac]] and signed away his **soul and service after death** to obtain it; the contract permitted the claim to pass to Xerac's successor if Xerac died. When brought near a card he carried, the shard formed a new card depicting the same unidentified woman in a different emotional state. Neither the cards' full purpose nor the woman's identity was explained to the party.

- **[[Campaigns/Sands of Desolation/Session Journal/A Second Session has Hit the Towers|A Second Session has Hit the Towers]] (Session 6):** During a private night watch, [[Worlds/Astodan/People/The Fox|the Fox]] brought an iron token Falatir recognized and spoke as someone familiar with his search. He referred to **two shards already obtained**, suggested more remained, and warned of difficult choices. This private discussion was not automatically known to his companions.
- **[[Campaigns/Sands of Desolation/Session Journal/Cave Divers be Like|Cave Divers be Like]] (Session 7):** Falatir spoke to the group about searching for **shards** and a **lost love**, confirming his grief without explaining Isabelle's identity or all the circumstances. He also watched for followers during the party's approach to the Mechanical Wonders.
- **[[Campaigns/Sands of Desolation/Session Journal/Falatir's Sacrifice|Falatir's Sacrifice]] (Session 9):** Suspicion centered on a **concealed coin** associated in the notes with a possible curse. Attempts to obtain answers led to conflict with [[Campaigns/Sands of Desolation/The Party/Thornwick|Thornwick]] and the revelation that Falatir's wedding ring was a [[The Wanderer's Guide to the Multiverse/Treasure/Ring of Mind Shielding|Ring of Mind Shielding]]. The exact coin effects and the ring's subsequent holder remain unknown. Falatir then made an apparently self-sacrificial choice amid demonic minotaurs and was no longer with the party. His fate was not confirmed at the time. **DM retrospective clarification:** Falatir expended his life to restore **Isabelle, his love**; this confirms the purpose of the sacrifice, not a permanent death beyond **Presumed Dead**.

- **[[Campaigns/Sands of Desolation/Session Journal/Isabelle 2, Electric Boogaloo|Isabelle 2, Electric Boogaloo]] (Session 10):** [[Campaigns/Sands of Desolation/The Party/Isabelle|Isabelle]], identified as Falatir's wife, joined as Ben's replacement character. Her arrival clarified the relationship retrospectively without establishing the exact mechanism of Falatir's sacrifice or his current whereabouts.
- **[[Campaigns/Sands of Desolation/Session Journal/We Meet the Fox|We Meet the Fox]] (Session 12):** A powerful visitor privately **claimed** to Isabelle and Thornwick that Falatir had recovered **two of five** soul fragments and offered his own soul in exchange for her return, leaving her incompletely restored. The visitor also claimed Falatir had entered servitude. These are statements by the visitor, **not independent confirmation** of the metaphysics, contract terms, or Falatir's survival.

- **[[Campaigns/Sands of Desolation/Session Journal/Leaving the Battlefield|Leaving the Battlefield]] (Session 27, retrospective context):** Isabelle recovers a third fragment from the Sovereign’s chamber after Falatir’s departure. This does not establish who separated the soul.
- **[[Campaigns/Sands of Desolation/Session Journal/Lore Galore|Lore Galore]] (Session 52):** Wiley clarifies three of four fragments recovered (initial card, Xerac, Sovereign). This supersedes the earlier two-of-five claim for current knowledge, not the historical testimony. Isabelle recalls the Fox’s claim that Xerac absorbed Falatir and an offer to restore him for compliance. Neither claim establishes Falatir’s present state or the contract’s enactment. See [[What Became of Falatir]].

> [!warning]- ✧ Reconstruction provenance (OOC)
> **Player recollection:** Falatir's ultimate motivation was to reunite with his deceased wife Isabelle by recovering soul fragments; the player recalls that he gave up his life in her place. This deeper explanation was **not fully established as public knowledge in the early sessions**. Keep early characters' dialogue and journals limited to what was learned at that point.
>
> **Status:** `Presumed Dead` is the player's selected assessment of Falatir's current state at the end of the Batch 6 historical checkpoint. His disappearance/sacrifice occurred in Session 9, hence `statusAsOf` still points to that last observed event. The status does **not** verify a corpse, a final death, or a release from Xerac's agreement. The later visitor's account of servitude is testimony, not proof.
>
> **Open questions:** The hidden coin is distinct from his wedding ring; no confirmed link establishes that it was the Fox's token or another earlier object. The wedding ring's later holder and the exact consequences of the Xerac contract remain unknown. Falatir’s home remains unknown. Ben later supplied his race, subclasses, level-13 sheet and appearance reference; precise build timing remains unresolved.

## Additional Details

### Unique Abilities

**Historical build (OOC):** Working level **11** at S9 disappearance (starting level 9, confirmed party milestone S6). Ben's retrospective clarification explicitly gives **Sorcerer 10 / Warlock 1 / Cleric 2** (total **13**); date of that build is not established. Preserve both as separate evidence instead of retroactively changing the S9 working level. The level-13 PDF supplied December 21 confirms Custom Lineage, Shadow Magic, Hexblade and Grave Domain and provides a mechanical sheet snapshot below. Exact timing of the sheet’s build relative to S9 remains unknown. The soul-fragment cards, Xerac's contract and the Fox's involvement do not identify a Warlock patron or class ability. See [[2026-12-10 Batch 21 Supplemental Clarifications]] and [[SOD_Phase3_Party_Level_Progression]].

### Inventory

- **Soul-fragment cards:** Falatir possessed at least one card before the encounter with Xerac; after acquiring the shard, a second card appeared. Their present whereabouts and function are unknown.
- **Wedding ring:** A [[The Wanderer's Guide to the Multiverse/Treasure/Ring of Mind Shielding|Ring of Mind Shielding]], identified during Session 9's confrontation. It was forcibly removed or taken; **do not assume Falatir still possesses it**.
- **Concealed coin and Fox's token:** Both appear in the record, but ownership, final location, and any connection between the two are **unconfirmed**. See [[Campaigns/Sands of Desolation/Mysteries/Falatir's Concealed Coin|Falatir's Concealed Coin]] and [[Campaigns/Sands of Desolation/Mysteries/The Fox's Token|The Fox's Token]].

> [!note]- Player clarification (OOC)
> [[2026-12-10 Batch 21 Supplemental Clarifications]]: Ben supplied the preferred full-body reference; no race inferred. The crown is reference artwork, not confirmed equipment.

> [!note]- Historical relationship and alignment boundaries (OOC)
> The Fox’s private S6 acquaintance/sponsor-like involvement is not confirmed warlock patronage, nor does Xerac’s signed contract establish warlock patronage. His conflict with Thornwick in S9 strained trust, not proof of permanent enmity. Neutral Evil is the legacy recorded alignment; the level-13 PDF explicitly lists **True Evil**. Because that is a nonstandard label and no direct equivalence is established, preserve the metadata alignment as Unknown and the sheet wording exactly. Mixed attitude retained. His historical level 11 and Ben’s sheet-confirmed level-13 class split remain separately recorded under the approved Stage 5 Pass 5 treatment; exact build timing is unresolved.


> [!note]- Level 13 character sheet — received December 21, 2026 (OOC)
> **Source:** [[Reconstruction/Sands of Desolation/Sources/DM & Player Clarifications/2026-12-21 Falatir - Character Sheet (Level 13).pdf|Falatir’s level-13 character sheet]] (pp. 1–2), supplied directly by Ben; see [[Reconstruction/Sands of Desolation/Production Supplemental Updates/2026-12-21 - Production Supplemental Update|December 21 Production supplemental update]]. This is a historical character-sheet snapshot with no established in-game effective date. It confirms the reported build, not an advancement after S9 or a change to Falatir’s fate.
>
> **Build:** Custom Lineage; Shadow Magic Sorcerer 10 / Hexblade Warlock 1 / Grave Domain Cleric 2; Haunted One background; sheet alignment **True Evil** (as written).
>
> | STR | DEX | CON | INT | WIS | CHA |
> | :---: | :---: | :---: | :---: | :---: | :---: |
> | 10 | 12 | 14 | 8 | 13 | 20 |
>
> **AC 19**, **maximum HP 66**, **initiative +1**, speed **30 ft.**, proficiency **+5**, displayed spell save **DC 18** and spell attack **+10**. Longsword **+10** to hit, **1d8 + 5** damage; Hexblade uses Charisma. Saving throws listed STR +0, DEX +1, CON +7, INT −1, WIS +1, CHA +10.
>
> **Features:** Eyes of the Dark (120-ft. darkvision; can see through Darkness cast with sorcery points), Strength of the Grave, Magical Guidance, Hound of Ill Omen, Hexblade’s Curse, Circle of Mortality, Eyes of the Grave, Channel Divinity: Path to the Grave. Feats: Lucky, Fey Touched. Metamagic: Twinned, Quickened, Subtle, Heightened.
>
> **Sheet inventory:** Monster Hunter Pack, Hexblade longsword, breastplate and shield, iron token, Horn of the Endless Maze; 83 gp and 1 sp. This does not establish their custody at S9 or afterwards. Languages listed Dwarfish and Common; Land Machines listed with proficiencies.
>
> **Listed spells (not a reconstructed prepared/known list):**
>
> | Level | Entries |
> | :---: | :--- |
> | 0 | Eldritch Blast, Booming Blade, Guidance, Mending, Thaumaturgy, Minor Illusion, Mold Earth, Mind Sliver, Blade Ward, Lightning Lure, Chill Touch |
> | 1 | Protection from Evil and Good (Cleric), Detect Magic (Cleric), Healing Word (Cleric), Shield, Charm Person, Command, Silvery Barbs |
> | 2 | Misty Step, Crown of Madness, Hold Person, Phantasmal Force, Darkness (slot or 2 sorcery points) |
> | 3 | Slow, Haste, Counterspell, Fireball |
> | 4 | Raulothim’s Psychic Lance |
> | 5 | Summon Draconic Spirit, Dominate Person, Hold Monster |
> | 6 | No spell listed |
>
> **Sheet verification:** Slots shown as 4+1 / 3 / 3 / 3 / 2 / 1 for levels 1–6; sorcery points listed **11/11** despite 10 listed Sorcerer levels. The combined spellcasting page is labeled Warlock/Cleric, Charisma, DC 18, +10. Preserve the displayed values as historical sheet evidence, not verified rules for every spell, resource maximum or actual S9 state. The sheet’s listed Perception +5 and passive Perception 15 are retained without recalculation. Exact subclass feature wording or custom adjustments not supplied remain unverified.
