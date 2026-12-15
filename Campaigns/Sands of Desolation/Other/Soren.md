---
type: Creature
subtype: PC
date: 11-15-2026
campaign: Sands of Desolation
world: Astodan
summary: Changeling Oathbreaker paladin; reportedly alive and imprisoned in the Pirate Kingdom as of S89.
status: Missing
aliases:
- Soren Hellborne
tags: []
attitude: Helpful
alignment: null
statusAsOf: '[[Krack a Lackin]]'
player: Emily
race: '[[Changeling]]'
class: '[[Paladin]]'
subclass: '[[Oathbreaker]]'
level: 17
startingLevel: 9
home: null
location: null
affiliations: []
relations:
- person: '[[Campaigns/Sands of Desolation/Other/Arthur Morgan|Arthur Morgan]]'
  type: Formerly shared physical body (Arthur extracted Session 46; believed dead at the time)
  certainty: Confirmed
- person: '[[Campaigns/Sands of Desolation/Other/Damien Castellanos|Damien Castellanos]]'
  type: Formerly shared physical body (destroyed Session 78)
  certainty: Confirmed
- person: '[[Worlds/Astodan/People/Sprout|Sprout]]'
  type: Adopted companion
  certainty: Soren testimony (Session 50)
image: '[[z_Assets/Sands of Desolation/Soren - Character Portrait.png]]'
party: Shadowfell
sharedBody: '[[Shared Body]]'
---

# Soren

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
> **Party:** `=this.party`
>
> **Status:** `INPUT[inlineSelect(option(Active), option(Away), option(Departed), option(Retired), option(Missing), option(Presumed Dead), option(Dead), option(Player Departed), option(Unknown)):status]`
>
> **Home:** `=this.home`
>
> **Last Known Location:** `=this.location`
>
> **Aliases:** `INPUT[inlineList:aliases]`


## Overview

Soren is a **third distinct person** who formerly shared one physical body with [[Campaigns/Sands of Desolation/Other/Arthur Morgan|Arthur Morgan]] and [[Campaigns/Sands of Desolation/Other/Damien Castellanos|Damien Castellanos]]. The player describes this as Arthur's **DID system**. All three should be treated as distinct individuals with their own agency; the existence of a shared body does not make their thoughts, decisions, personal histories, or relationships interchangeable.

Soren's first **significant identified involvement** in the reconstructed campaign chronology relates to events in [[Session of Nat 20s|Session 17]]. The later DM recollection establishes a confession to certain original party members; the exact timing of that conversation is unverified.

## Description & Personality

Soren is a changeling paladin and a distinct individual who formerly inhabited the same shapeshifting body as [[Campaigns/Sands of Desolation/Other/Damien Castellanos|Damien Castellanos]], formerly shared with [[Campaigns/Sands of Desolation/Other/Arthur Morgan|Arthur Morgan]]. The December 2026 player-supplied character reference depicts Soren with red hair, red eyes and dark adventuring attire. The former shared body had a prosthetic leg until its destruction in Session 78; the scarred, red-haired, red-eyed fighter seen in the vision of the devastated settlement is not confirmed to represent his usual form.

Soren has a **direct, irreverent, and forceful** manner. He is willing to resort to extreme violence, and his confession regarding the devastated Outskirts settlement demonstrates the severity of which he is capable. Yet he also displays attachment and concern for others: he has aided companions in danger and regards [[Worlds/Astodan/People/Sprout|Sprout]] as his adopted child following Arthur’s apparent death. His fierce attachment to those he cares about exists alongside his capacity for destructive behavior. The full nature of his personal allegiances and motivations remains incompletely understood by the party.

## Background & History

How the shared-body arrangement began remains unknown. Soren confessed responsibility for the devastated Outskirts settlement; the circumstances are recorded in Campaign History & Knowledge. After Graves extracted Arthur, Soren and Damien survived in the shared body and received a prosthetic leg. Soren regards Sprout as his adopted child. The surviving occupants traveled with the Shadowfell group until the shared body was destroyed in Session 78. The legacy label **“Soren Hellborne”** is preserved for link compatibility; its use as a definitive surname remains unconfirmed.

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

Soren’s relationship with Sprout and shared-body relationship with Damien are established; his patron’s identity was not known to the party; broader allegiances and long-term goals remain unresolved. No personal animosity or general behavioral profile is inferred from a single retrospective account of violence.

## Campaign History & Knowledge

- **[[Session of Nat 20s|Session 17]] — Devastated Outskirts orc settlement:** The party encountered the aftermath of an exceptionally violent attack. The player confirms **Soren** as responsible; Wiley later recalled **Soren confessed** about the massacre to **Diane, Grayson, Thornwick and Weary**. The timing of the confession relative to the recorded investigation and any other witnesses are not established. Preserve the earlier investigative uncertainty until the confession in the chronology.

- **[[Campaigns/Sands of Desolation/Session Journal/Leaving the Battlefield|Leaving the Battlefield]] (Session 27 — likely identification):** The recording names Soren in connection with a summoned-gauntlet counterattack after Jonks tries to seize an engine hemisphere. Jonks is knocked unconscious; the shared body later helps stabilize him. The player considers Soren the likely actor given the violence and gauntlet, but exact moments of control are unverified.

- **[[Campaigns/Sands of Desolation/Session Journal/To the Infinidungeon!|To the Infinidungeon!]] (Session 28):** The shared body temporarily leaves the main company on a sidequest during the Infinite Mausoleum expedition. The individual in control and the details of the sidequest are unknown. Historical bodily presence is tracked on [[Shared Body]].

- **[[Campaigns/Sands of Desolation/Session Journal/We Forget Consent|We Forget Consent]] (Session 43):** Encounters [[Worlds/Astodan/People/Intrix|Intrix]], who addresses the collective as a weapon unaware of its nature. The patron’s identity was not established at that encounter.

- **[[Campaigns/Sands of Desolation/Session Journal/Perserverance|Perserverance]] (Session 46):** Arthur is extracted and believed dead at the time. Soren is not established dead.

- **[[Campaigns/Sands of Desolation/Session Journal/Perserverance|Perserverance]] (supplemental player evidence):** Graves shoots off the shared body’s leg, extracts Arthur with a chest device and knocks the survivors unconscious through pain. Isabelle must drag them to safety. They lose access to Arthur’s abilities. Emily recalls subsequent grief and reckless disregard for their own lives; specific later actions await reconstruction. A prosthesis is obtained later, possibly Session 47; timing unverified.

- **[[Campaigns/Sands of Desolation/Session Journal/Zach Dies Again|Zach Dies Again]] (Session 47):** The surviving shared-body occupants persuade Thornwick to redirect his destructive outburst toward a building. A replacement peg leg is seared onto the stump; provider unknown. Arthur remains dead.

- **[[Campaigns/Sands of Desolation/Session Journal/When you mess with the Bean|When you mess with the Bean]] (Session 48):** Shared-body combat presence is supported by initiative and player recollection; independent actions not recovered.

- **[[Campaigns/Sands of Desolation/Session Journal/The Whole Burrito|The Whole Burrito]] (Session 49):** Explores [[Worlds/Astodan/Places/Renline|Renline]] with [[Campaigns/Sands of Desolation/The Party/Ozzy|Ozzy]].

- **[[Campaigns/Sands of Desolation/Session Journal/Let us Battle!|Let us Battle!]] (Session 53):** Uses Create Bonfire to ignite a siege engine. Spell-effect discussion concerns the shared body; no new permanent rule established.

- **[[Campaigns/Sands of Desolation/Session Journal/The Battle Rages On|The Battle Rages On]] (Session 54):** Receives healing from [[Campaigns/Sands of Desolation/The Party/Wynn|Wynn]].

- **[[Campaigns/Sands of Desolation/Session Journal/Bring Back Bang!|Bring Back Bang!]] (Session 55):** Pours a cauldron’s contents onto two Radiant Idols.

- **[[Campaigns/Sands of Desolation/Session Journal/Thornwick Fingered Gideon... TO DEATH!!!|Thornwick Fingered Gideon... TO DEATH!!!]] (Session 56):** Shared body likely present at the final battle (DM recollection); individual actions and control unknown.

- **[[The Shadows Loom]] (Session 64):** Both Soren and Damien are recorded making Wisdom saves during the expedition; the exact speaker of the shared-body account of anger and loss is uncertain.

- **[[Waffles cries after a rock]] (Session 66):** Explains that he and [[Damien Castellanos]] have reached an agreement about sharing their body; they do not know how they came to coexist and share the goal of killing [[Graves Hellborne]].

- **[[Two Against the Night]] (Session 74):** Battles a Nightwalker alongside Jonks, dealing a reported **227 damage in one turn** before resistance adjustments are known, and delivers the killing blow. JJ dies during the encounter; Jonks obtains a mysterious sphere.

- **[[Quicky Licky Thornwicky]] (Session 78):** The shared body is destroyed during the northern spire assault.

> [!note]- Private character knowledge — Soren
> Soren awakens chained to a wall in the sixth layer of the Abyss. An enormous demonic being approaches him. He cannot hear his former companions. The being’s identity, intentions and Soren’s individual mechanics remain unknown. The surviving party has not been shown to know these details.

## Shared Body

[[Shared Body]] carries the historical physical statistics, level, shared equipment and common experiences. Soren's distinct agency, class and personal experiences belong in this full PC profile when supported by evidence. The note is outside the folder-scoped traveling roster.

> [!warning]- ✧ Reconstruction Provenance (OOC spoilers)
> The campaign note-taker confirms **Soren committed the massacre**, and later clarified that the speaker Wiley remembered confessing was Soren. Wiley remembers the confession being heard by Diane, Grayson, Thornwick and Weary, but is unsure of additional witnesses or exactly when it happened. Therefore it is **not purely OOC knowledge**; do not assert that every party member knew before the confession.
>
> The note-taker **tentatively** remembers that Soren encountered someone being bullied and responded with disproportionate violence. Who was involved, the precise circumstances, and whether this was the complete motive are unknown. Do not attribute details to Soren beyond that qualified recollection.
>
> Sources: original [[Session of Nat 20s|Session 17]] journal, Zach's two handwritten pages dated January 31, 2025, and the note-taker's Batch 6 clarification. The session's vision of a scarred, red-eyed, red-haired fist fighter describes what the party perceived, **not a confirmed baseline description of Soren**. The legacy name “Soren Hellborne” needs confirmation before treating Hellborne as an established surname.

**OOC character-build confirmation (Emily, November 2026):** Soren is an **Oathbreaker paladin**. This identifies his subclass, not the controller or motive in any particular earlier scene.

- **[[Campaigns/Sands of Desolation/Session Journal/Burn that shit|Burn that shit]] (Session 38):** Approaches the riot, picks up Diane following Thrax’s roar and experiences inability to lie during Wild Magic.

- **[[Campaigns/Sands of Desolation/Session Journal/Highlander Rules|Highlander Rules]] (Session 40):** Shared-body presence supported by player recollection; control of individual scenes not established.

Arthur was believed dead after extraction in Session 46; the surviving shared-body anchor remained active until its destruction in Session 78. Independent mechanics remain unverified; see the private awakening scene above.

- **[[Campaigns/Sands of Desolation/Session Journal/Code Names for Gay Sex|Code Names for Gay Sex]] (Session 50):** Helps dislodge the engine from the burning coach, then leaves with [[Worlds/Astodan/People/Sprout|Sprout]], whom he says he adopted after Arthur’s apparent death. **Private encounter:** his unnamed patron calls him a child of change, warns of a force approaching along Dragon Pass and directs him via Guildscape toward [[Worlds/Astodan/Places/Woods of Wonder|Woods of Wonder]]. Mentions Havoc, Withengar (transcription matches existing name) and Solaris (unverified). Soren seeks Arthur’s return and the Pirate King’s death. The patron asks him not to reveal the source of the information; party does not know its identity.

- **[[Campaigns/Sands of Desolation/Session Journal/Pong Lenis|Pong Lenis]] (Session 51):** Probably the companion hunting near the forest (player recollection); speaker attribution uncertain. No connection established between the observed ordinary fox and the Fox entity.

- **[[Campaigns/Sands of Desolation/Session Journal/Lore Galore|Lore Galore]] (Session 52):** Surviving shared-body roster advances with the party; Damien is the identified speaker in the discussion with Narci. Do not attribute all shared-body actions or knowledge to Soren independently.

- **[[Krack a Lackin]] (Session 89):** Damien contacts Diane through her sending stone and reports that Arthur, Damien and Soren are imprisoned in the Pirate Kingdom. Requests rescue and secrecy; no reply to Diane’s follow-up. This is reported survival, not verified individual physical whereabouts.

## Additional Details
> [!warning]- ✧ Session 21 possible appearance — unconfirmed
> Zach's note uses "third personality" during [[Campaigns/Sands of Desolation/Session Journal/A Mound of Flesh|A Mound of Flesh]], and the player believes **Soren** would be the explanation if someone other than Arthur and Damien was involved. No independent recording or in-character introduction confirms Soren appeared at that moment. Do **not** assign his actions or motives based on this uncertain scene.

**Roster checkpoint:** Presumed Dead following S78, now **Missing (S89)** after Damien’s message to Diane reporting the trio imprisoned in the Pirate Kingdom. Exact site and independent confirmation remain unavailable. Shadowfell was the former group assignment and last party-known region; private awakening details remain restricted. Starting level **9** and final historical working level **17** at the destruction of the body in S78; race metadata is Changeling as confirmed by the campaign note-taker. Independent post-awakening mechanics, precise whereabouts and inventory remain unverified. See [[Shared Body]] for historical statistics.


### Unique Abilities

Independent abilities not yet verified.

### Inventory

Independent inventory not yet verified. See [[Shared Body]] for former shared equipment.

> [!note]- Private character knowledge / reconstruction context
> [[A Voice in the Void]] (Session 80.5): Zayn tells Arthur that Soren and his brother are physically present but badly damaged and spiritually absent, and that Arthur is key to restoring them. This is Zayn’s account heard by Arthur, not independent confirmation of their state, nor either traveling party’s knowledge.

> [!warning]- Private character knowledge — The Unforgetting
> In [[The Unforgetting]], Soren undergoes the reported memory procedure and receives a permanent chest scar. Emily’s later clarification confirms the red soul was Soren, green Damien; only these two entered Xander’s body, no blue soul. He recognizes a mother and sister; their identities remain unresolved. Quintex reports another aspect is with Damien; later restricted evidence establishes Intrix as their one patron. The ice devil is Jimminey (player confirmation, recognition by Soren unverified). Party-facing status was Presumed Dead at the earlier checkpoint and is Missing as of S89. See [[Reconstruction/Sands of Desolation/Grand Campaign Review/Private Encounter - The Trio in the Pirate Kingdom|restricted private encounter]].

> [!warning]- Stage 2 — restricted supplemental evidence
> Latest reported private circumstances: see [[Reconstruction/Sands of Desolation/Grand Campaign Review/Private Encounter - The Trio in the Pirate Kingdom|restricted private encounter]]. The trio share one patron, [[Intrix]], manifesting in three forms; the association is retrospective/restricted, not assumed party knowledge. As of S89 the exact Sending reports all three alive and imprisoned, and the approved status is Missing. The old shared body remains destroyed. Independent post-separation mechanics remain unknown.

> [!warning]- Stage 2 — restricted supplemental evidence
> On June 25, 2026 Emily described Soren as technically lab-grown to be a war machine. This is player testimony about his combat-oriented history, not proof of the origin of his preexisting soul, creators or precise procedure. Intrix’s December 14 account hints that Soren was a former Chosen of Hostility and threatens him if he returns to his earlier ways; Soren does not know the former identity (Emily’s report). Keep both claims restricted, with exact history unresolved. See [[Reconstruction/Sands of Desolation/Grand Campaign Review/Private Encounter - The Trio in the Pirate Kingdom|restricted private encounter]].
