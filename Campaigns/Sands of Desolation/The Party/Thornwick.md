---
type: Creature
subtype: PC
date: 03-29-2026
campaign: Sands of Desolation
world: Astodan
summary: Exiled fairy king seeking his son; he attributes his ruined kingdom and skull curse to Baba Eris Whitewood.
status: Active
aliases:
- Thornwick Nightshade
tags: []
attitude: Helpful
alignment: Chaotic Good
statusAsOf: '[[Campaigns/Sands of Desolation/Session Journal/Thornwick Fingered Gideon... TO DEATH!!!|Thornwick Fingered Gideon... TO DEATH!!!]]'
player: Dalton
race: '[[Fairy]]'
class: '[[Fighter]]'
subclass: null
level: 15
startingLevel: 9
home: '[[Feywild]]'
location: '[[Worlds/Astodan/Places/Gaia''s Cradle|Gaia''s Cradle]]'
affiliations: []
relations:
- person: '[[Worlds/Astodan/People/Baba Eris Whitewood]]'
  type: Enemy; Thornwick attributes his exile and skull curse to her
  certainty: Confirmed
- person: '[[Worlds/Astodan/People/Gork|Gork]]'
  type: Has sidekick
  certainty: Confirmed (December 4–5 clarification)
image: '[[z_Assets/Sands of Desolation/Thornwick.jpg]]'
---

# Thornwick

> [!fas-infobox] ✧ Party Member Overview
> ![[z_Assets/Sands of Desolation/Thornwick.jpg|240]]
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

**Level history (OOC):** Starting level 9 (Session 1); current/final level 13 at the Session 37 reconstruction checkpoint, based on shared party progression. Returned in Session 37; existing Away status retained pending worldbuilding. Working level 14 at Batch 14 (exact award session unverified).

Thornwick Nightshade is a **fairy and exiled king** whose face bears a **skull fused to it by a curse**. He wields an extraordinary ancient axe that was later enchanted to hover at his side. His family's signet ring is a powerful personal reminder of the kingdom and son taken from him; the fused skull-mask was **not** removed when a separate axe-related transformation was dispelled. His exact clothing, stature, and other physical features beyond his fairy nature and curse are not firmly documented.

## Background & History

Thornwick says that [[Worlds/Astodan/People/Baba Eris Whitewood|Baba Eris Whitewood]] ruined his kingdom, exiled him from the Fey realm, and attached the skull to his face. After the party defeated her in [[Campaigns/Sands of Desolation/Session Journal/Isabelle 2, Electric Boogaloo|Session 10]], his curse and some of his lost history remained unresolved. Recovering his signet ring in [[Campaigns/Sands of Desolation/Session Journal/Amorphous Dreams|Session 11]] brought back memories of his family, including a missing son. [[Campaigns/Sands of Desolation/The Party/Diane|Diane]] later scryed on the son in [[Campaigns/Sands of Desolation/Session Journal/We find Thornwick's Son|Session 13]] and saw him alive in an unidentified castle, near a powerful winged undead being. The son remains unreunited with Thornwick, and the location and allegiance of those around him remain unknown.

## Personality & Motivations

**Finding and protecting his son** is Thornwick's clearest ongoing personal goal. His reactions to his family ring, the dream visions, and Diane's scrying show that the loss of his family weighs heavily on him. He is **direct and willing to intervene physically**: he tore Gideon's hemisphere free, challenged Falatir during the coin dispute, helped Weary up the Caldera steps, and tried to block Arthur from reaching the sword. His confrontation with Baba Eris and continued concern over the skull-mask make uncovering the causes and consequences of his exile a significant thread. The record does not yet prove a concrete plan to reclaim his throne or restore his kingdom; keep those possibilities separate from established motivations.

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

- **[[Campaigns/Sands of Desolation/Session Journal/Battle for the Bulge|Battle for the Bulge]] (Session 5) — Gideon's hemisphere:** In the final stretch of the battle with [[Gideon]], Thornwick succeeded on a **Strength check** and physically tore the mysterious [[The Hemisphere of Gideon|hemisphere]] out of Gideon's chest. This is confirmed by the player's retrospective recollection and the historical journal; the battle's final moments were not recorded.
- **[[Campaigns/Sands of Desolation/Session Journal/A Second Session has Hit the Towers|A Second Session has Hit the Towers]] (Session 6) — Fox token and Arthur's confidence:** During a watch at the cave, Thornwick noticed an imprint resembling the iron token previously brought by [[The Fox]]. He found the shape familiar from his past, but could not place it; it stirred a feeling of **sorrow**. In a separate private conversation, [[Arthur Morgan|Arthur]] told Thornwick that his outward appearance was a disguise adopted in response to prejudice and mistreatment. Arthur's actual appearance was not disclosed in the recording. Neither confidence was established as general party knowledge.

> [!warning]- ✧ Reconstruction provenance (OOC)
> The token's connection to Thornwick's past has **not** been explained. Do not infer an established alliance or enmity between Thornwick and the Fox. The Gideon check is player-corroborated but missing from audio. Evidence: Session 5 written account, B10 and the approved journals.

- **[[Campaigns/Sands of Desolation/Session Journal/Cave Divers be Like|Cave Divers be Like]] (Session 7) — Thornwick's account of Baba Eris:** He told companions that [[Worlds/Astodan/People/Baba Eris Whitewood|Baba Eris Whitewood]], a hag from the Fey realm, destroyed his kingdom, exiled him to the Material Plane, and fused a skull to his face. He woke from a troubling vision of a hag and warned that "she is coming." These are Thornwick's reported experiences and accusations; the hag was not physically encountered during this session.
- **[[Campaigns/Sands of Desolation/Session Journal/Cave Divers be Like|Cave Divers be Like]] (Session 7) — Matching symbol:** When [[Worlds/Astodan/People/Drax|Drax]] and [[Worlds/Astodan/People/Thrax|Thrax]] displayed the banner carried by duergar raiders, Thornwick recognized the emblem as matching the mark on his flesh. The connection suggests [[Worlds/Astodan/People/Baba Eris Whitewood|Baba Eris]] may be involved, but it does **not** establish who commands the raids. See [[Campaigns/Sands of Desolation/Mysteries/Who Is Behind the Duergar Raids|Who Is Behind the Duergar Raids?]].
- **[[Campaigns/Sands of Desolation/Session Journal/Falatir's Sacrifice|Falatir's Sacrifice]] (Session 9) — Confrontation with Falatir:** Thornwick and [[Campaigns/Sands of Desolation/The Party/Falatir|Falatir]] came close to fighting as suspicions about a concealed coin escalated. A wedding ring was forcibly removed, but the record does not establish whether Falatir's finger was severed. Falatir later departed after his apparent sacrifice.

> [!warning]- ✧ Batch 3 reconstruction provenance (OOC)
> Thornwick's account identifies Baba Eris as his persecutor, and the duergar banner bears a matching emblem, but the raiders' employer and the mechanics of the curse remain unconfirmed. The hag-associated token discussed in Session 7 is not proven identical to the Fox's iron token or Falatir's later concealed coin.

- **[[Campaigns/Sands of Desolation/Session Journal/Falatir's Sacrifice|Falatir's Sacrifice]] (Session 9):** The subsequent session's opening recap places Thornwick's discovery that he had a **son** and acquisition of an extraordinary axe before Session 10. The source does not fully establish the earlier encounter or the axe's official name.
- **[[Campaigns/Sands of Desolation/Session Journal/Isabelle 2, Electric Boogaloo|Isabelle 2, Electric Boogaloo]] (Session 10):** Confronted [[Baba Eris Whitewood]] inside a cavern in the [[Grey Mountains]]. The party defeated the hag and a monstrous giant identified for Bestiary purposes as a [[The Wanderer's Guide to the Multiverse/Bestiary/Mouth of Grolantor|Mouth of Grolantor]].
- **[[Campaigns/Sands of Desolation/Session Journal/Amorphous Dreams|Amorphous Dreams]] (Session 11):** Recovered his family signet ring from the cavern aftermath; it triggered powerful memories of his kingdom and son. A dark figure in a dream appeared consistent with [[Worlds/Astodan/People/The Fox|the Fox]], but its identity was not named to Thornwick. The guild altered his axe to hover at his side.
- **Personal mystery:** [[Where Is Thornwick's Son|Where is Thornwick's missing son?]] This remains unresolved by the end of Session 12.
- **[[Campaigns/Sands of Desolation/Session Journal/We Meet the Fox|We Meet the Fox]] (Session 12):** Learned the axe has a curse affecting non-dwarf wielders and changing their stature. [[Diane]] used *[[The Wanderer's Guide to the Multiverse/Spells/Greater Restoration|Greater Restoration]]* to undo the immediate physical transformation. His **separate fused skull-mask curse remained**. A dark visitor taunted him about his kingdom and son and induced him to agree to play an unclear game; no precise binding terms were established. The visitor's identity as [[Worlds/Astodan/People/The Fox|the Fox]] is confirmed only out of character.

- **[[Campaigns/Sands of Desolation/Session Journal/We find Thornwick's Son|We find Thornwick's Son]] (Session 13):** [[Campaigns/Sands of Desolation/The Party/Diane|Diane]] successfully scryed upon Thornwick's missing son, tentatively called **Johnwick Nightshade** (spelling unverified), showing him alive in an unknown castle near a winged intelligent undead figure. The figure noticed and destroyed the scrying sensor. Thornwick was relieved yet uneasy. [[Worlds/Astodan/People/The Fox|The Fox]]'s connection to Thornwick's mask and [[Campaigns/Sands of Desolation/The Party/Grayson|Grayson]]'s coin remains a lead, not proof that the two objects are identical.
- **[[Campaigns/Sands of Desolation/Session Journal/The Session of Surge|The Session of Surge]] (Session 15):** While in [[Worlds/Astodan/Places/New Phyrexia|New Phyrexia]], Wild Magic briefly made Thornwick miniature and imposed an ally-contact condition. These were temporary effects; their exact carryover should not be assumed.

- **[[Campaigns/Sands of Desolation/Session Journal/Travel & Lore for Weary|Travel & Lore for Weary]] (Session 19):** Received counsel from [[Worlds/Astodan/People/Narci|Narci]] about his missing son, responsibility, and what kind of father he would be.
- **[[Campaigns/Sands of Desolation/Session Journal/Into the Fiery Butthole|Into the Fiery Butthole]] (Session 20):** Enlarged himself and tried to block [[Campaigns/Sands of Desolation/The Party/Arthur Morgan|Arthur]]'s advance during the struggle over the sword.
- **[[Campaigns/Sands of Desolation/Session Journal/A Mound of Flesh|A Mound of Flesh]] (Session 21):** Fought the living mound and attempted to prevent [[Campaigns/Sands of Desolation/The Party/Arthur Morgan|Arthur]]'s attacks on companions.

- **[[Campaigns/Sands of Desolation/Session Journal/Away to the Caldera!|Away to the Caldera!]]:** Accompanied the party toward [[Worlds/Astodan/People/Cinderfang|Cinderfang]] and the [[Worlds/Astodan/Places/Luciferian Caldera|Caldera]]. During the handling of the [[Campaigns/Sands of Desolation/Mysteries/The Hemisphere of Gideon|hemisphere]] at the fiendish gate, another companion's stumble nearly pulled him onto its dangerous exposed side.
- **[[Campaigns/Sands of Desolation/Session Journal/Free of the Sword|Free of the Sword]]:** Joined the group investigating the lightning-wreathed obelisk and was later reported flying around the [[Worlds/Astodan/Places/Luciferian Caldera|Caldera]] while enormously enlarged. The spell or ability involved is not firmly established.
- **[[Campaigns/Sands of Desolation/Session Journal/A Soul of Light|A Soul of Light]]:** Rejoined the others at the crater rim and continued toward the descent into the [[Worlds/Astodan/Places/Luciferian Caldera|Caldera]].

- **[[Campaigns/Sands of Desolation/Session Journal/To the Infinidungeon!|To the Infinidungeon!]] (Session 28):** Temporarily steps away from the main company on a sidequest while the others enter the [[Worlds/Astodan/Places/Infinite Mausoleum|Infinite Mausoleum]]. Dalton plays [[Campaigns/Sands of Desolation/The Party/Jingles|Jingles]] during the separation. See [[Reconstruction/Sands of Desolation/Phase 3/SOD_Phase3_Batch12_Thornwick_and_Damien_Wastes_Expedition|Wastes expedition]] for the separately played search for his son through the Wastes. Status: **Away**.

- **[[Campaigns/Sands of Desolation/Session Journal/Death of a Wanderer|Death of a Wanderer]] (Session 36):** In a separate scene, [[Worlds/Astodan/People/Evil Noisy Owlbear|Evil Owlbear]] attempts unsuccessfully to turn Thornwick and [[Campaigns/Sands of Desolation/The Party/Arthur Morgan|Arthur]] against the party. Main party did not witness this; Thornwick remains Away.

- **[[Campaigns/Sands of Desolation/Session Journal/Duality of Mason|Duality of Mason]] (Session 37):** Returns to the party with [[Campaigns/Sands of Desolation/The Party/Arthur Morgan|Arthur]]; [[Worlds/Astodan/People/Gork|Gork]] is identified as his assistant.

- **[[Campaigns/Sands of Desolation/Session Journal/Burn that shit|Burn that shit]] (Session 38):** [[Worlds/Astodan/People/Thrax|Thrax]] temporarily takes his axe, claims to know where his son is and who holds him. The axe returns by an unclear mechanism.

- **[[Campaigns/Sands of Desolation/Session Journal/Highlander Rules|Highlander Rules]] (Session 40):** Apparently attacks the Greymonts during the ball, goes down and is captured after the party escapes.

- **[[Campaigns/Sands of Desolation/Session Journal/We Invent Consent|We Invent Consent]] (Session 42):** Capture reported in the notes; Wiley places it at the ball. The later Session 43 journal establishes the rescue date; Missing status applies through Session 42 only.

- **[[Campaigns/Sands of Desolation/Session Journal/We Forget Consent|We Forget Consent]] (Session 43):** Freed from captivity by [[Campaigns/Sands of Desolation/The Party/Ozzy|Ozzy]] and [[Campaigns/Sands of Desolation/Other/Damien Castellanos|Damien Castellanos]] using two Wish spells. His leg restraint was eventually removed. A wild magic surge exchanges Intelligence and Wisdom; duration is unknown.

- **[[Campaigns/Sands of Desolation/Session Journal/The Meetings Keep Dragon On|The Meetings Keep Dragon On]] (Session 45):** Expresses obligation to Ozzy for the rescue and helps distribute revised pamphlets at the summit.

- **Batch 13 clarification:** Wiley identifies the facility from which Thornwick was rescued in Session 43 as [[Worlds/Astodan/Places/The Pit|The Pit]]; geographical location unknown.

- **[[Campaigns/Sands of Desolation/Session Journal/Zach Dies Again|Zach Dies Again]] (Session 47):** Grieves the exchange of [[Worlds/Astodan/People/Gork|Gork]]’s soul for [[Campaigns/Sands of Desolation/The Party/Ozzy|Ozzy]]’s return, damages the cart, then redirects his anger toward a building after persuasion. A deck draw (likely Talons) destroys magical possessions including his Bag of Holding; his artifact axe vanishes to an unknown location rather than being destroyed (Wiley confirms the identity). His [[The Wanderer's Guide to the Multiverse/Treasure/Belt of Giant Strength|Belt of Giant Strength]] remains because of a prior Wish preventing removal.

- **[[Campaigns/Sands of Desolation/Session Journal/When you mess with the Bean|When you mess with the Bean]] (Session 48):** Attendance tentatively recalled; no specific combat action recovered.

- **[[Campaigns/Sands of Desolation/Session Journal/The Whole Burrito|The Whole Burrito]] (Session 49):** Sharpens an axe at [[Worlds/Astodan/Places/Renline|Renline]]; its relationship to the displaced artifact is unknown.

- **[[Campaigns/Sands of Desolation/Session Journal/Code Names for Gay Sex|Code Names for Gay Sex]] (Session 50):** Charms the Efreeti with his Stone Rune. Three wishes change his son’s heart, transport the party and cart outside Renline, and secure a promised item against the darkness. The request to restore Arthur fails; the reddish note and promised weapon remain unresolved. See [[Campaigns/Sands of Desolation/Quest Board/Reunite Thornwick with His Son|Reunite Thornwick with His Son]] and [[Campaigns/Sands of Desolation/Mysteries/Where Is Thornwick's Son|Where Is Thornwick's Son]]. Player recalls likely absence in Sessions 51–52; location after Renline unconfirmed.

- **[[Campaigns/Sands of Desolation/Session Journal/Let us Battle!|Let us Battle!]] (Session 53):** Receives the [[Campaigns/Sands of Desolation/Other/Fairy Avenger|Fairy Avenger]] from the Efreeti’s final wish and destroys a siege tower.

- **[[Campaigns/Sands of Desolation/Session Journal/The Battle Rages On|The Battle Rages On]] (Session 54):** Participates in the east-gate initiative.

- **[[Campaigns/Sands of Desolation/Session Journal/Thornwick Fingered Gideon... TO DEATH!!!|Thornwick Fingered Gideon... TO DEATH!!!]] (Session 56):** Kills [[Worlds/Astodan/People/Gideon|Gideon]], likely with Finger of Death; exact spell unconfirmed.

## Additional Details


### Unique Abilities

- **Inability to Undress:** A lasting magical effect from a Wish accidentally granted by Weary’s Wild Magic surge. Clothing reappears, repairs or reasserts itself if he tries to remove or destroy it. See [[Reconstruction/Sands of Desolation/Phase 3/SOD_Phase3_Batch12_Thornwick_and_Damien_Wastes_Expedition|Wastes expedition]].

### Inventory

> [!note]- Additional character art
> **Thornwick on his axe**
> ![[z_Assets/Sands of Desolation/Thornwick on his Axe.jpg|360]]
