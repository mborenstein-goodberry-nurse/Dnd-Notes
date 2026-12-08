---
type: Creature
subtype: PC
date: 04-09-2026
campaign: Sands of Desolation
world: Astodan
player: Mason
race: '[[Tiefling]]'
class: '[[Sorcerer]]'
subclass: '[[Wild Magic - Revised]]'
level: 15
startingLevel: 9
status: Active
statusAsOf: '[[Campaigns/Sands of Desolation/Session Journal/Thornwick Fingered Gideon... TO DEATH!!!|Thornwick Fingered Gideon... TO DEATH!!!]]'
home: '[[Tangambalanga]]'
location: '[[Worlds/Astodan/Places/Gaia''s Cradle|Gaia''s Cradle]]'
affiliations: []
relations:
- person: '[[Worlds/Astodan/People/Ernon Quest|Ernon Quest]]'
  type: Father
  certainty: Confirmed
- person: '[[Worlds/Astodan/People/Divari Quest|Divari Quest]]'
  type: Mother
  certainty: Confirmed
- person: '[[Worlds/Astodan/People/Havoc|Havoc]]'
  type: Former soul-consuming adversary; released during Hero's Bane exchange
  certainty: Confirmed
- person: '[[Diane]]'
  type: Wife
  certainty: Confirmed
- person: '[[Warrick]]'
  type: Younger brother
  certainty: Confirmed
- person: '[[Wonder]]'
  type: Sister-in-law
  certainty: Confirmed
- person: '[[Lunitari]]'
  type: Private encounter after Wild Magic surge; patron influence not fully understood
  certainty: Confirmed
- person: '[[Worlds/Astodan/People/Buster|Buster]]'
  type: Has imp companion
  certainty: Confirmed by player review (Session 31)
aliases:
- Weary Quest
- Weary Consistently Chaotic Oddball Quest
summary: Tiefling Wild Magic sorcerer from Tangambalanga, husband of Diane; scarred by a soul-consuming sword containing
  Havoc.
image: '[[z_Assets/Sands of Desolation/Weary Quest.jpg]]'
tags: []
---

# Weary

> [!fas-infobox] ✧ Party Member Overview
> ![[z_Assets/Sands of Desolation/Weary Quest.jpg|240]]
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

## Description

**Level history (OOC):** Starting level 9 (Session 0–1); current/final level 13 at the Session 37 reconstruction checkpoint, based on shared party progression. Original character plan establishes level 9. Level 14 by October 17, 2025, not applied to July checkpoint. Working level 14 at Batch 14 (exact award session unverified).

The original character plan lists Weary as **Sorcerer 9 at the beginning of Sands of Desolation**.

Weary Quest is a tiefling sorcerer with innate Wild Magic, born into a prominent, quasi-noble metalworking family in [[Tangambalanga]], within the [[Griffin Empire]]. The family smelted and crafted fine goods; the heat tolerance associated with tieflings suited the work.

Weary uses the campaign-specific sorcerer subclass **[[Wild Magic - Revised|Wild Magic - Revised]]** from *The Dungeon Coach's DC Wild Magic Bundle* (v2.0). Rather than relying on standard 5e surge mechanics, this variant uses a deteriorating **Surge Die** for casting spells of 1st level or higher, Metamagic-enhanced surge risk, and a d300 surge table. Its subclass progression provides greater opportunities to shape or control surges. The full mechanical quick reference is in [[Weary - Character Reference]].

*Rules source: DC Wild Magic Bundle, v2.0, pp. 3, 5-9, 17 (user-provided PDF). These rules describe increasing instability during casting; Weary's childhood experience of suppressed, pent-up magic is player-established backstory rather than a feature specified by this PDF.*


## Appearance & Personal Details

His original illustrated description depicts **purple skin, dark-blue hair, and curling horns behind his ears**. His natural left eye is blue; his right eye is red. The Havoc-related discoloration extends from his right hand and arm across his right chest. The older character design describes a silver-white shirt, blue vest, brown split-back coat for his tail, and a **family pendant: a gold-covered blood vial marked with a Q**. The document does not establish whether this is the same vial his father once used to manage surges.

His fidgeting, animated tail, flamboyant humor, and guardedness with strangers are emphasized in the old notes. His hobbies include card tricks, acting with *Disguise Self*, illusions, clothing and fashion, reading adventures, and gambling. His full name is **Weary Consistently Chaotic Oddball Quest**. These descriptions are sourced to the historic character design; the precise time each feature or habit arose is not independently dated.

*Source: original Google Docs information sheets, pp. 7–8.*

## Background & History

As a child, Weary enjoyed the ease and power of his magical ability, but his unpredictable surges posed risks to himself and others. His father, [[Ernon Quest]], experimented with a blood vial and other methods to manage the problem, eventually forbidding Weary from using magic at all.

His mother is named [[Divari Quest]] in the recovered family notes (which contain a contradictory parental-role label for Divari).

A bitter rivalry developed between Weary and his younger brother, [[Warrick]]. During a fight between them, Warrick pushed their father aside when he tried to intervene. Weary accidentally unleashed years of pent-up magic in a catastrophic surge, scarring Warrick, breaking one of his horns, and warping part of the family home. Overwhelmed by guilt, Weary fled.

While traveling, Weary met [[Diane]] at a tavern; they began exploring the world together. He came to use magic more often despite the continuing surges, fearing that prolonged suppression could cause another devastating release.


## Personality & Motivations

Before meeting Diane, Weary enjoyed travel but feared taking responsibility. His guilt about injuring Warrick and his concern about the danger of uncontrolled magic remain central to his history. He uses magic proactively rather than suppressing it, despite the risk of individual surges.

His experience with [[Havoc]] made him reconsider how he lived. Marrying Diane marked a commitment to mutual protection, not the resolution of all his fears or family troubles.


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

### Before the first campaign

Weary grew up in [[Tangambalanga]], where his family's craft and status gave him a privileged but troubled upbringing. His uncontrollable Wild Magic, the failed efforts to suppress it, and the fight that injured his brother [[Warrick]] led him to run away. He later met [[Diane]] and traveled with her.

### First Astodan-series campaign

During the mission in [[Resurgence|the Resurgence]], Weary found an exceptionally powerful sword containing [[Havoc]]. The entity whispered to him, urged harm, progressively consumed his soul, and prevented him from confiding in Diane. Weary could not rid himself of the weapon. During the final confrontation with Warrick, [[Wonder]] took the sword from Weary, leaving a red mark from his **right hand to his right eye**, understood as a scar upon his soul. Warrick's demon-summoning ritual instead produced massive necrotic spires across the world.

### Between campaigns — roughly one year

Weary and Diane married and lived for a time in [[Sun Home]]. Weary maintained written contact with his parents after having fled his family home, but their replies suddenly stopped. He and Diane returned to [[Tangambalanga]], discovered his family missing, and searched without success. They were subsequently summoned to [[Isabel's Castle]]. His family's fate was **still unknown at the start of Sands of Desolation**.

See [[Campaigns/Sands of Desolation/Session Journal/Session 0|Session 0]]. This foundation comes from the player's retrospective account (2026-11-05), not a recovered first-campaign transcript. Later revelations should be added in the sessions in which they were learned.

- **[[Campaigns/Sands of Desolation/Session Journal/We Give a Celestial a Piss Kink|We Give a Celestial a Piss Kink]] (Session 4) — The hidden towers:** Weary cast *[[The Wanderer's Guide to the Multiverse/Spells/Dispel Magic|Dispel Magic]]* to expose the concealed [[Tower of Icarus]]. The corrupted magical wellspring triggered a harmful Wild Magic surge that summoned a hostile [[The Wanderer's Guide to the Multiverse/Bestiary/Glabrezu|Glabrezu]]. Later, he attempted to join [[Campaigns/Sands of Desolation/The Party/Arthur Morgan|Arthur]] and [[Campaigns/Sands of Desolation/The Party/Cain|Cain]] in their antics around the imprisoned idol, but [[Diane]] stopped him.
- **[[Campaigns/Sands of Desolation/Session Journal/A Second Session has Hit the Towers|A Second Session has Hit the Towers]] (Session 6) — Hemisphere and escape:** After [[Thornwick]] recovered the [[Campaigns/Sands of Desolation/Mysteries/The Hemisphere of Gideon|hemisphere]], Weary cast *[[The Wanderer's Guide to the Multiverse/Spells/Nystul's Magic Aura|Nystul's Magic Aura]]* to conceal its magical signature. He used *[[The Wanderer's Guide to the Multiverse/Spells/Vortex Warp|Vortex Warp]]* to move [[Campaigns/Sands of Desolation/The Party/Diane|Diane]] across a gap and his [[The Wanderer's Guide to the Multiverse/Treasure/Astral Shard|Astral Shard]] to reposition himself. He then cast twinned *[[The Wanderer's Guide to the Multiverse/Spells/Polymorph|Polymorph]]* so that he and Diane could attempt to rescue their falling companions as giant owls. Later, his *[[The Wanderer's Guide to the Multiverse/Spells/Mordenkainen's Private Sanctum|Mordenkainen's Private Sanctum]]* triggered a neutral Wild Magic surge during the cave camp.
- **Session 6 — Private encounter with [[Lunitari|Lunitari]]:** Weary experienced an apparent future life with an older [[Campaigns/Sands of Desolation/The Party/Diane|Diane]], then recognized that the scenario was false. The visitor revealed herself as [[Worlds/Astodan/People/Lunitari|Lunitari]], associated with magic, illusions, knowledge and trickery, and said she had answered his magical call. Weary objected to her impersonation of his wife. The DM explained out of character that the earlier neutral surge had attracted a **neutral patron**; the exact ongoing obligations and effects were not disclosed. Weary did **not** share the encounter with the whole party at this checkpoint.

> [!warning]- ✧ Reconstruction provenance (OOC)
> Lunitari's name was explicitly spelled out in recording segment B10 (Session 6); the canonical filename is `Lunitari.md`. The patron outcome is OOC mechanical context rather than a publicly known party revelation. No additional spells, subclass abilities, or permanent new character powers have been inferred. Evidence: B06–B07, B09–B10 and the approved journals.

- **[[Campaigns/Sands of Desolation/Session Journal/We find Thornwick's Son|We find Thornwick's Son]] (Session 13):** Created temporary leather treads for the caravan using [[The Wanderer's Guide to the Multiverse/Spells/Creation|Creation]] in [[Worlds/Astodan/Places/The Wastes|the Wastes]]. His Wild Magic began behaving more unpredictably near the necrotic spire.
- **[[Campaigns/Sands of Desolation/Session Journal/Blueberry Weary|Blueberry Weary]] (Session 14):** A Wild Magic surge inflated him into a round ball. His normal purple coloration inspired the table's **"blueberry"** nickname.
- **[[Campaigns/Sands of Desolation/Session Journal/The Session of Surge|The Session of Surge]] (Session 15):** Suffered several temporary surge effects including gills and an inability to breathe air; he ended his inflated form with [[The Wanderer's Guide to the Multiverse/Spells/Dispel Magic|Dispel Magic]]. Later gained **60-foot [[The Wanderer's Guide to the Multiverse/Dictionary/Truesight|Truesight]]** and privately saw scars, tubing, machinery, and hidden equipment beneath [[Worlds/Astodan/People/Graves Hellborne|Graves Hellborne]]'s illusory appearance. The Truesight was **still active at the close of Session 15**. Its later expiration belongs to the as-yet-unreconstructed Session 15.5/16 transition.

- **[[Campaigns/Sands of Desolation/Session Journal/A Nice Chat with the Pirate King|A Nice Chat with the Pirate King]] — Private conversation:** Still experiencing temporary Truesight, Weary observed that the concealed machinery beneath [[Worlds/Astodan/People/Graves Hellborne]]’s apparent form was **very clearly a life-support system**. Graves did not confirm that purpose verbally, and the reason he needs it or whether it provides **other functions or advantages** is unknown. During their discussion of [[Campaigns/Sands of Desolation/Mysteries/The Necrotic Spires]], Weary personally knew that **his brother [[Worlds/Astodan/People/Warrick|Warrick]] had cast the ritual**, having **witnessed it firsthand** in the earlier campaign. He intentionally **kept this knowledge from Graves**. Graves mentioned an uncorrupted living soul but did not identify it. The shorthand about Weary’s luck remains unexplained.
- **[[Campaigns/Sands of Desolation/Session Journal/A Deal Broken|A Deal Broken]]:** A Wild Magic surge **accidentally deafened the party** during the storm pursuit. This was temporary scene-level disruption, not a continuing condition.
- **[[Campaigns/Sands of Desolation/Session Journal/Session of Nat 20s|Session of Nat 20s]]:** Traveled with the group into Foo Fighter territory and investigated a devastated Outskirts settlement.

- **[[Campaigns/Sands of Desolation/Session Journal/A Nice Chat with the Pirate King|A Nice Chat with the Pirate King]] (Session 15.5) — Curse clarification:** Wiley identified the note about Weary's “converted luck” as a curse from [[Campaigns/Sands of Desolation/The Party/Grayson|Grayson]]. The player confirms the curse reverses the face value of a rolled die for **24 hours**, before normal bonuses (on a d20, 17 becomes 4). Its precise application time is unknown.
- **[[Campaigns/Sands of Desolation/Session Journal/Travel & Lore for Weary|Travel & Lore for Weary]] (Session 19):** Reunited with his younger brother [[Worlds/Astodan/People/Warrick|Warrick]] and discussed the missing parents, the alleged false Hell-gate bargain, and the lost sword. Offered to help Warrick if he found a way out of his pact.
- **[[Campaigns/Sands of Desolation/Session Journal/Into the Fiery Butthole|Into the Fiery Butthole]] (Session 20):** Carried the [[Campaigns/Sands of Desolation/Mysteries/The Hemisphere of Gideon|hemisphere]] into the [[Worlds/Astodan/Places/Luciferian Caldera|Luciferian Caldera]] when the cart could not fit. Recognized [[Campaigns/Sands of Desolation/Other/Havoc's Sword|Havoc's Sword]] in a flesh mound; attempted to restrain companions drawn toward it.
- **[[Campaigns/Sands of Desolation/Session Journal/A Mound of Flesh|A Mound of Flesh]] (Session 21):** Was swallowed by the living mound and later healed by [[Campaigns/Sands of Desolation/The Party/Diane|Diane]]. Took the recovered sword, felt the missing part of his soul, and apparently struck a bargain with its voice. The player **tentatively recalls** an exchange to free [[Worlds/Astodan/People/Havoc|Havoc]] in return for regaining his soul and avoiding consumption. Fulfillment and exact terms are **unconfirmed**.

- **[[Campaigns/Sands of Desolation/Session Journal/Away to the Caldera!|Away to the Caldera!]]:** While holding [[Campaigns/Sands of Desolation/Other/Havoc's Sword|Hero's Bane]], privately met [[Worlds/Astodan/People/Havoc|Havoc]], who displayed the missing slice of Weary's soul and proposed release terms: additional soul fragments or killing [[Worlds/Astodan/People/The Sovereign|the Sovereign]]. No return of the fragment was documented in this encounter.
- **[[Campaigns/Sands of Desolation/Session Journal/Free of the Sword|Free of the Sword]]:** After [[Campaigns/Sands of Desolation/The Party/Grayson|Grayson]] took Hero's Bane and vanished during a witnessed exchange, [[Worlds/Astodan/People/Havoc|Havoc]] manifested before the party and Weary's missing soul fragment was **restored**. The precise bargain and Grayson's fate remain unknown.
- **[[Campaigns/Sands of Desolation/Session Journal/A Soul of Light|A Soul of Light]]:** Confirmed he possessed his whole soul again, though some of the earlier red coloration remained. Used *[[The Wanderer's Guide to the Multiverse/Spells/Invisibility|Invisibility]]* on [[Worlds/Astodan/People/Luz|Luz]] during the crater-rim approach; her glow still marked the ground.

- **[[Campaigns/Sands of Desolation/Session Journal/Leaving the Battlefield|Leaving the Battlefield]] (Session 27):** Witnessed [[Worlds/Astodan/People/Wonder|Wonder]] regain her body in [[Worlds/Astodan/People/The Sovereign|the Sovereign]]'s chamber. After leaving the [[Worlds/Astodan/Places/Luciferian Caldera|Caldera]], she reunited with his brother [[Worlds/Astodan/People/Warrick|Warrick]].
- **[[Campaigns/Sands of Desolation/Session Journal/A Fucking Hydra of all Things...|A Fucking Hydra of all Things...]] (Session 30):** Drew Throne from the genuine [[Campaigns/Sands of Desolation/Other/Deck of Many Things|Deck of Many Things]]. Standard effect grants a claim to a monster-held keep and enhanced Persuasion; location and possession not established.
- **[[Campaigns/Sands of Desolation/Session Journal/We Be Fishing|We Be Fishing]] (Session 31):** Killed the [[The Wanderer's Guide to the Multiverse/Bestiary/Aboleth|Aboleth]] with [[The Wanderer's Guide to the Multiverse/Spells/Scorching Ray|Scorching Ray]] after lifting it into the air; acquired [[Worlds/Astodan/People/Buster|Buster]] through a Wild Magic surge.
- **[[Campaigns/Sands of Desolation/Session Journal/A Rest Before Battle|A Rest Before Battle]] (Session 32):** Received a second chance from [[Worlds/Astodan/People/Lunitari|Lunitari]]: take devotion seriously, cultivate magic and show her his best spell next meeting.

- **[[Campaigns/Sands of Desolation/Session Journal/A Whole Thang|A Whole Thang]] (Session 34):** Experiences a Wild Magic surge while helping [[Campaigns/Sands of Desolation/The Party/Noisy Owlbear|Owlbear]] after he sinks into the earth.

- **[[Campaigns/Sands of Desolation/Session Journal/Into Sirvana|Into Sirvana]] (Session 35):** Travels through [[Worlds/Astodan/Places/The Hellton|the Hellton]] and agrees to investigate [[Campaigns/Sands of Desolation/Mysteries/Owlbear’s Vision of the Past|Owlbear’s vision]].

- **[[Campaigns/Sands of Desolation/Session Journal/Death of a Wanderer|Death of a Wanderer]] (Session 36):** Finds a book of old lineages in the restricted library section; dispels its magic and a Wild Magic surge starts a fire. Recovery of the book is unconfirmed.

- **[[Campaigns/Sands of Desolation/Session Journal/Duality of Mason|Duality of Mason]] (Session 37):** Discusses dwarven runecraft with [[Worlds/Astodan/People/Thrax|Thrax]] and examines the magic-dampening hall.

- **[[Campaigns/Sands of Desolation/Session Journal/Burn that shit|Burn that shit]] (Session 38):** Experiences Wild Magic during the riot aftermath and Owlbear’s cremation.

- **[[Campaigns/Sands of Desolation/Session Journal/We Invent Consent|We Invent Consent]] (Session 42):** Expelled from a bar; reason unknown.

- **Separate Wastes expedition:** A Wild Magic surge accidentally granted Thornwick a Wish, enabling him to escape a dangerous encounter and causing a lasting inability to undress. See [[Reconstruction/Sands of Desolation/Phase 3/SOD_Phase3_Batch12_Thornwick_and_Damien_Wastes_Expedition|Wastes expedition]].
- **[[Campaigns/Sands of Desolation/Session Journal/Highlander Rules|Highlander Rules]] (Session 40):** Escapes the escalating combat alongside Diane, using Dimension Door to evacuate Arthur’s shared-body companions unwillingly.

- **[[Campaigns/Sands of Desolation/Session Journal/We Forget Consent|We Forget Consent]] (Session 43):** Lunitari warns in a dream of a crossroads and a possible dragon attack, recommending that he bring [[Worlds/Astodan/People/Joseph Caldwell|Joseph Caldwell]] to the meeting.

- **[[Campaigns/Sands of Desolation/Session Journal/Touching Kona's Wood|Touching Kona's Wood]] (Session 44):** Invites Joseph to Helm; likely reveals the Omnomicon to Kona. His keep is placed in the northeastern Griffin Empire (player recalls Tangambalanga).

- **[[Campaigns/Sands of Desolation/Session Journal/The Meetings Keep Dragon On|The Meetings Keep Dragon On]] (Session 45):** Arranges Joseph’s attendance and performs with Thornwick to draw the delegates’ attention.

- **[[Campaigns/Sands of Desolation/Session Journal/When you mess with the Bean|When you mess with the Bean]] (Session 48):** Participates in the Helm encounter; level 14 is supported by the October 17 sheet and reminder.

- **[[Campaigns/Sands of Desolation/Session Journal/The Whole Burrito|The Whole Burrito]] (Session 49):** Recalls his land; visits [[Worlds/Astodan/Places/Drinkie Pad|Drinkie Pad]] with [[Campaigns/Sands of Desolation/The Party/Diane|Diane]] and [[Campaigns/Sands of Desolation/The Party/Wynn|Wynn Vozen]]. The original journal places his land in Draconia, but the player confirms [[Worlds/Astodan/Places/Weary's Keep|Weary's Keep]] is in [[Worlds/Astodan/Places/Tangambalanga|Tangambalanga]]; historical discrepancy retained in the session provenance.

- **[[Campaigns/Sands of Desolation/Session Journal/Code Names for Gay Sex|Code Names for Gay Sex]] (Session 50):** Learns from [[Worlds/Astodan/People/Pong Lenis|Pong Lenis]] that records of [[Worlds/Astodan/Places/Weary's Keep|Weary's Keep]] and its lands exist; becomes intoxicated and is retrieved by [[Campaigns/Sands of Desolation/The Party/Isabelle|Isabelle]]. Existing keep location retained.

- **[[Campaigns/Sands of Desolation/Session Journal/Pong Lenis|Pong Lenis]] (Session 51):** Feeds raw chaotic magic to the [[Campaigns/Sands of Desolation/Other/Rejuvenation Engine|Rejuvenation Engine]], restoring its motion and drawing it into orbit. Closes his magical vent after sensing that prolonged feeding might drain his life force or soul. A voluntary surge produces a second, draconic tail; duration unknown. Attempts to contact Damien and Warrick without reply.

- **[[Campaigns/Sands of Desolation/Session Journal/Lore Galore|Lore Galore]] (Session 52):** Acquires five [[Campaigns/Sands of Desolation/Other/The Fox's Cursed Coins|The Fox's Cursed Coins]] from [[Worlds/Astodan/People/Zorth|Zorth]]; becomes unwilling to relinquish them. Eventually removes all five and suffers **15 damage** (subsequently healed). Helps move the engine to [[Worlds/Astodan/People/Narci|Narci]]; it is transferred to an elemental attendant, not confirmed delivered to the tree. Recalls Havoc while learning the greater forces’ lore. Personal objective: [[Campaigns/Sands of Desolation/Quest Board/Find Weary's Family|Find Weary's Family]].

- **[[Campaigns/Sands of Desolation/Session Journal/Let us Battle!|Let us Battle!]] (Session 53):** Uses transmuted acid Fireball against the northern siege force.

- **[[Campaigns/Sands of Desolation/Session Journal/The Battle Rages On|The Battle Rages On]] (Session 54):** Experiences a Wild Magic vision of [[Worlds/Astodan/People/Bastion|Bastion]] falling and [[Worlds/Astodan/People/Bane|Bane]] before a necrotic rift in the [[Worlds/Astodan/Places/Tree of Life|Tree of Life]]. Good, bad or natural surge classification unknown. See [[Campaigns/Sands of Desolation/Mysteries/Weary's Vision of the Tree of Life|Weary's Vision of the Tree of Life]].

- **[[Campaigns/Sands of Desolation/Session Journal/Bring Back Bang!|Bring Back Bang!]] (Session 55):** Attempts to free [[Campaigns/Sands of Desolation/The Party/Diane|Diane]] from domination using acid; summons a draconic spirit.

- **[[Campaigns/Sands of Desolation/Session Journal/Thornwick Fingered Gideon... TO DEATH!!!|Thornwick Fingered Gideon... TO DEATH!!!]] (Session 56):** Present at the final battle according to the original attendance field and established player convention; individual actions unknown.

## Additional Details

[[Aceso Aid]] — Weary and Diane's shared caravan, drawn in and described by the original character notes (p. 9). The player tentatively dates receiving it to after their marriage.


> [!warning]- ✧ Out-of-Character Knowledge
> The pre-campaign history is based on a retrospective player account. Preserve the order in which later-session information becomes known; do not backfill future reveals into Session 1. Do not assume Diane knew about Havoc while Weary was magically prevented from telling her.

> [!note]- Additional character art
> **Diane and Weary**
> ![[z_Assets/Sands of Desolation/Diane and Weary.jpg|360]]

> [!note]- OOC later progression evidence
> See [[SOD_Phase3_Batch12_Supplemental_Evidence|Batch 12 supplemental evidence]] for player-confirmed later multiclass/patron information. Exact timing remains unverified; the historical checkpoint is unchanged.
