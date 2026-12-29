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
  type: Brother by personal identification; former shared-body occupant
  certainty: Confirmed personal identification and historical shared body; no biological kinship established
- person: '[[Campaigns/Sands of Desolation/Other/Damien Castellanos|Damien Castellanos]]'
  type: Brother by personal identification; former shared-body occupant
  certainty: Confirmed personal identification and historical shared body; no biological kinship established
- person: '[[Worlds/Astodan/People/Sprout|Sprout]]'
  type: Reported adopted child; former familiar of Arthur
  certainty: Soren testimony S50; no biological kinship or new magical bond established
- person: '[[Worlds/Astodan/People/Graves Hellborne|Graves Hellborne]]'
  type: Adversary; shares goal of killing Graves with Damien
  certainty: Public S66 account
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

Soren has a **direct, irreverent, and forceful** manner. He is willing to resort to extreme violence, and his confession regarding the devastated Outskirts settlement demonstrates the severity of which he is capable. Yet he also displays attachment and concern for others: he has aided companions in danger and regards [[Worlds/Astodan/People/Sprout|Sprout]] as his adopted child following Arthur’s apparent death. His fierce attachment to those he cares about exists alongside his capacity for destructive behavior. He seeks Arthur’s return, cares for his brothers and Sprout, and shares Damien’s goal of killing Graves. His Oathbreaker subclass does not establish evil alignment; Helpful attitude and unspecified alignment remain distinct.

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

Soren’s relationship with Sprout and former shared-body relationship with his brothers are established; his patronage was not generally known to the party; he shares Damien’s stated adversarial goal concerning Graves. Broader allegiances and origins remain unresolved; no biological parentage or definitive earlier identity is established.

## Campaign History & Knowledge

- **[[Session of Nat 20s|Session 17]] — Devastated Outskirts orc settlement:** The party encountered the aftermath of an exceptionally violent attack. The player confirms **Soren** as responsible; Wiley later recalled **Soren confessed** about the massacre to **Diane, Grayson, Thornwick and Weary**. The timing of the confession relative to the recorded investigation and any other witnesses are not established. Preserve the earlier investigative uncertainty until the confession in the chronology.

- **[[Campaigns/Sands of Desolation/Session Journal/Leaving the Battlefield|Leaving the Battlefield]] (Session 27 — likely identification):** The recording names Soren in connection with a summoned-gauntlet counterattack after Jonks tries to seize an engine hemisphere. Jonks is knocked unconscious; the shared body later helps stabilize him. The player considers Soren the likely actor given the violence and gauntlet, but exact moments of control are unverified.

- **[[Campaigns/Sands of Desolation/Session Journal/To the Infinidungeon!|To the Infinidungeon!]] (Session 28):** The shared body temporarily leaves the main company on a sidequest during the Infinite Mausoleum expedition. The individual in control and the details of the sidequest are unknown. Historical bodily presence is tracked on [[Shared Body]].

- **[[Campaigns/Sands of Desolation/Session Journal/Burn that shit|Burn that shit]] (Session 38):** Approaches the riot, picks up Diane following Thrax’s roar and experiences inability to lie during Wild Magic.

- **[[Campaigns/Sands of Desolation/Session Journal/Highlander Rules|Highlander Rules]] (Session 40):** Shared-body presence supported by player recollection; control of individual scenes not established.

- **[[Campaigns/Sands of Desolation/Session Journal/We Forget Consent|We Forget Consent]] (Session 43):** Encounters [[Worlds/Astodan/People/Intrix|Intrix]], who addresses the collective as a weapon unaware of its nature. Soren’s familiarity with Intrix was noted, but the exact patronage was not established for the group at this encounter.

- **[[Campaigns/Sands of Desolation/Session Journal/Perserverance|Perserverance]] (Session 46):** Arthur is extracted and believed dead at the time. Soren is not established dead.

- **[[Campaigns/Sands of Desolation/Session Journal/Perserverance|Perserverance]] (supplemental player evidence):** Graves shoots off the shared body’s leg, extracts Arthur with a chest device and knocks the survivors unconscious through pain. Isabelle must drag them to safety. They lose access to Arthur’s abilities. Emily recalls subsequent grief and reckless disregard for their own lives; specific later actions await reconstruction. A peg leg is seared onto the stump in S47; provider unknown.

- **[[Campaigns/Sands of Desolation/Session Journal/Zach Dies Again|Zach Dies Again]] (Session 47):** The surviving shared-body occupants persuade Thornwick to redirect his destructive outburst toward a building. A replacement peg leg is seared onto the stump; provider unknown. Arthur remains believed dead at that checkpoint.

- **[[Campaigns/Sands of Desolation/Session Journal/When you mess with the Bean|When you mess with the Bean]] (Session 48):** Shared-body combat presence is supported by initiative and player recollection; independent actions not recovered.

- **[[Campaigns/Sands of Desolation/Session Journal/The Whole Burrito|The Whole Burrito]] (Session 49):** Explores [[Worlds/Astodan/Places/Renline|Renline]] with [[Campaigns/Sands of Desolation/The Party/Ozzy|Ozzy]].

- **[[Code Names for Gay Sex]] (Session 50):** Helps dislodge the engine from the burning coach, then leaves with Sprout, whom he says he adopted after Arthur’s apparent death.

> [!note]- S50 — private patron encounter
> The unnamed patron calls him a child of change, warns of a force approaching along Dragon Pass and directs him via Guildscape toward [[Worlds/Astodan/Places/Woods of Wonder|Woods of Wonder]]. Havoc, Withengar and Solaris (unverified name) are mentioned; no additional patronage established. Soren refers to his father's attack and the loss of his leg, seeks Arthur’s return and the Pirate King’s death. Personal paternal identification is not proof of biological parentage or which son Graves demanded. The patron asks Soren not to reveal the source of the information; subsequent clarification is not backdated.

- **[[Campaigns/Sands of Desolation/Session Journal/Pong Lenis|Pong Lenis]] (Session 51):** Probably the companion hunting near the forest (player recollection); speaker attribution uncertain. No connection established between the observed ordinary fox and the Fox entity.

- **[[Campaigns/Sands of Desolation/Session Journal/Lore Galore|Lore Galore]] (Session 52):** Surviving shared-body roster advances with the party; Damien is the identified speaker in the discussion with Narci. Do not attribute all shared-body actions or knowledge to Soren independently.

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



Arthur was believed dead after extraction in Session 46; the surviving shared-body anchor remained active until its destruction in Session 78. Independent mechanics remain unverified; see the private awakening scene above.




- **[[Krack a Lackin]] (Session 89):** Damien contacts Diane through her sending stone and reports that Arthur, Damien and Soren are imprisoned in the Pirate Kingdom. Requests rescue and secrecy; no reply to Diane’s follow-up. This is reported survival, not verified individual physical whereabouts.

## Additional Details
> [!warning]- ✧ Session 21 possible appearance — unconfirmed
> Zach's note uses "third personality" during [[Campaigns/Sands of Desolation/Session Journal/A Mound of Flesh|A Mound of Flesh]], and the player believes **Soren** would be the explanation if someone other than Arthur and Damien was involved. No independent recording or in-character introduction confirms Soren appeared at that moment. Do **not** assign his actions or motives based on this uncertain scene.

**Roster checkpoint:** Presumed Dead following S78, now **Missing (S89)** after Damien’s message to Diane reporting the trio imprisoned in the Pirate Kingdom. Exact site and independent confirmation remain unavailable. Shadowfell was the former group assignment and last party-known region; private awakening details remain restricted. Starting level **9** and final historical working level **17** at the destruction of the body in S78; race metadata is Changeling as confirmed by the campaign note-taker. Independent post-awakening mechanics, precise whereabouts and inventory remain unverified. See [[Shared Body]] for historical statistics.


### Unique Abilities

**Historical build (OOC):** Changeling Oathbreaker Paladin, starting working 9 and final historical working 17 at S78. S27 summoned-gauntlet retaliation likely his (exact control transitions uncertain); unable to lie during S38 Wild Magic effect, not inherently unable to lie. S53 Create Bonfire demonstrated; S74 battle reported **227 damage in one turn** before resistance adjustments known. Do not derive intrinsic damage dice, number of attacks, repeatable feature or additional class from that event.

Independent post-awakening abilities and inventory remain unverified; see existing restricted evidence below.

### Inventory

Independent inventory not yet verified. See [[Shared Body]] for former shared equipment.

> [!note]- Private character knowledge / reconstruction context
> [[A Voice in the Void]] (Session 80.5): Zayn tells Arthur that Soren and his brother are physically present but badly damaged and spiritually absent, and that Arthur is key to restoring them. This is Zayn’s account heard by Arthur, not independent confirmation of their state, nor either traveling party’s knowledge.




### Recovered memories and current circumstances
> [!warning]- Private character experience — [[The Unforgetting]] (Session 86.5)
> In the Hell encounter, the devil known at the time as [[Quintex, the Unforgetting|Quintex]] elicits visions, leaving a permanent chest scar; no independent mechanical effect is established. Soren recognizes his mother and sister. At a family dinner an unfamiliar young reddish-brown-haired man collapses; Soren experiences the man's perspective and wonders if he was that person. The mother attempts to save him with magic. During a subsequent procedure, Graves and Zayn appear to argue; Karnet and Godric are present, alongside a fifth figure named Drax in Emily’s September account (historical Arcana Unleashed roster names Thrax). The procedure’s purpose, fifth figure's exact identity and connection to the organization’s dissolution remain unverified.
>
> Soren sees two souls entering the body. Later Emily/Wiley clarification establishes the body was Xander’s, red Soren and green Damien entered it, no blue soul; the glow in the vision does not establish a third soul. The mother’s dark rose tattoo beneath her left eye is not an identification as Rose or either of Graves’s wives. In the farewell vision she gives Soren a coin with a blue-purple spiral and **Xander** in Druidic, then departs; current possession is not established. Graves behaves paternally in the visions, which do not independently establish family identity or the historical sequence. [[Sanica Priest]] and [[Evangeline Tempest]] remain distinct; see [[Trio Origin Theory]] and [[Graves Wives Shared Identity Theory]].
>
> Soren conceals selected details from Quintex, who reports another aspect is with Damien. The ice devil encountered in Hell is Jimminey per Emily; recognition by Soren is unverified. No established route or timeline connects his initial S78 sixth-layer Abyss awakening with this Hell encounter.

> [!warning]- OOC and private recovery (December 14 report, not a play date)
> On June 25, 2026 Emily described Soren as technically lab-grown to be a war machine; this does not establish the origin of his earlier soul or its creator. Intrix hints that Soren was a former Chosen of Hostility, knows his pre-Xander identity, and warns against his earlier ways. Soren does not know that former identity; no definite earlier name, current title or public allegiance follows.
>
> The December 14, 2026 player clarification establishes one patron, [[Intrix]], appearing in three forms tailored to Arthur, Damien and Soren. [[Quintex, the Unforgetting|Quintex]] is Intrix’s concealment alias, not another patron; not all manifestations have been identified. [[Iferit]] is a separate individual, not a second patron. Historical knowledge and independent class mechanics are not implied. See [[Reconstruction/Sands of Desolation/Grand Campaign Review/Private Encounter - The Trio in the Pirate Kingdom|restricted private encounter]].
>
> Intrix reassembled Soren and Damien’s dispersed souls through the recovery process, completed when he accidentally woke Damien. They can converse freely again; ability to transform, independent physical state and current build remain untested. Arthur is imprisoned elsewhere inside a construct, and their sister helps Damien discover him. No full reunion, escape, restoration of the shared body, or certain chronology with Zayn’s recall report is established.

> [!warning]- December preliminary one-shot report (OOC)
> Emily reports an extensive conversation between [[Campaigns/Sands of Desolation/Other/Damien Castellanos|Damien]]/Soren and [[Worlds/Astodan/People/Zayn Elrash|Zayn Elrash]]. She tentatively identifies “Wuflric” (owner renders Wulfric) as possibly Soren’s original name; not confirmed. She suspects [[Worlds/Astodan/People/Sylas|Sylas]] (text spelling Silas) is mind-controlling or swaying [[Worlds/Astodan/People/Graves Hellborne|Graves]]. The preliminary text did not settle speakers, chronology or knowledge; the fuller account is now recorded separately below. Do not establish a new alias, change parentage or resolve the trio’s origin. [[Reconstruction/Sands of Desolation/Sources/DM & Player Clarifications/2026-12 - Emily Preliminary One-Shot Texts.txt|Emily’s preliminary one-shot texts]].

> [!warning]- Session 91.5 — restricted follow-up to the shared storyline
> In [[Campaigns/Sands of Desolation/Session Journal/The Weight of a Mantle|The Weight of a Mantle (Session 91.5)]], [[Campaigns/Sands of Desolation/Other/Damien Castellanos|Damien]] recovers the [[The Wanderer's Guide to the Multiverse/Languages/Druidic|Druidic]]-inscribed coin from the earlier memory; it likely corresponds to the coin bearing **Xander** in [[Campaigns/Sands of Desolation/Session Journal/The Unforgetting|The Unforgetting (Session 86.5)]], but the new recap does not repeat the inscription or design. The conversation with Xander’s mother, sister’s repair, and [[Worlds/Astodan/People/Zayn Elrash|Zayn]]’s revelations are principally recounted from Damien’s perspective. Emily explicitly says that **Damien and Soren do not know the details of the named historical event** that brought the Chosen together, even though she knows them OOC. Soren’s precise awareness of the other private conversation details is unconfirmed. The possible earlier name Wuflric/Wulfric remains an unconfirmed preliminary lead; no alias, original identity, prior Chosen timeline or personal control of the cube is established. Emily’s references to conditioning on her boys do not establish identical mechanics or a proven chain of controllers. No change to body, status, inventory, location or shared-party knowledge.
>
> *Sources: [[Campaigns/Sands of Desolation/Session Journal/The Weight of a Mantle|The Weight of a Mantle (Session 91.5)]]; [[Reconstruction/Sands of Desolation/Sources/DM & Player Clarifications/2026-12-29 - Emily Session 91.5 Follow-Up.txt|Emily’s December 29 follow-up]]; [[Reconstruction/Sands of Desolation/Sources/DM & Player Clarifications/2026-12 - Emily Preliminary One-Shot Texts.txt|Emily’s preliminary one-shot texts]].*
