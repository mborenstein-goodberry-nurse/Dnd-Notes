---
type: Creature
subtype: PC
date: 11-14-2026
campaign: Sands of Desolation
world: Astodan
summary: Changeling paladin; contacts Diane in S89 to report the trio imprisoned in the Pirate Kingdom.
status: Missing
aliases:
- Damien
- Damian
tags: []
attitude: Helpful
alignment: null
statusAsOf: '[[Krack a Lackin]]'
player: Emily
race: '[[Changeling]]'
class: '[[Paladin]]'
subclass: Modified Oath of Treachery (Unearthed Arcana; homebrew)
level: 17
startingLevel: 9
home: null
location: null
affiliations:
- organization: '[[Worlds/Astodan/Organizations/Phantom Blades|Phantom Blades]]'
  role: Possible association
  status: Unknown
  certainty: Suspected
relations:
- person: '[[Campaigns/Sands of Desolation/Other/Arthur Morgan|Arthur Morgan]]'
  type: Brother by personal identification; former shared-body occupant
  certainty: Confirmed personal identification and historical shared body; no biological kinship established
- person: '[[Campaigns/Sands of Desolation/Other/Soren|Soren]]'
  type: Brother by personal identification; former shared-body occupant
  certainty: Confirmed personal identification and historical shared body; no biological kinship established
- person: '[[Worlds/Astodan/People/Graves Hellborne|Graves Hellborne]]'
  type: Reported upbringing by Graves; subsequently adversary
  certainty: Damien testimony S43; shared goal S66; parentage and programming unverified
- person: '[[Thornwick]]'
  type: Companion; intends to repay assistance by helping find his son
  certainty: Confirmed S66
- person: '[[Worlds/Astodan/People/Sylas|Sylas]]'
  type: Reported creator
  certainty: Damien testimony S52; nature of creation unknown
- person: '[[Campaigns/Sands of Desolation/The Party/Ozzy|Ozzy]]'
  type: Companion and partner in Thornwick’s rescue
  certainty: S43 witnessed rescue; historical connection
image: '[[z_Assets/Sands of Desolation/Damien - Character Portrait.png]]'
party: Shadowfell
sharedBody: '[[Shared Body]]'
---

# Damien Castellanos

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

Damien is a **distinct person** who formerly shared a single physical body with [[Campaigns/Sands of Desolation/Other/Arthur Morgan|Arthur Morgan]]. During a private scene in [[We Meet the Fox|Session 12]], Arthur introduced Damien to [[Diane]] and [[Weary]]. The conversation did not establish how this arrangement began or whether the rest of the party knew.

## Description & Personality

Damien is a changeling paladin and a distinct individual who formerly inhabited the same shapeshifting body as [[Campaigns/Sands of Desolation/Other/Soren|Soren]], formerly shared with [[Campaigns/Sands of Desolation/Other/Arthur Morgan|Arthur Morgan]]. The December 2026 player-supplied character reference depicts Damien with dark brown hair, a serious expression and dark adventuring attire. The shared body had a prosthetic leg until its destruction in Session 78.

Damien tends to be **resourceful, observant, and guarded**. He is willing to scout dangerous areas, infiltrate hostile locations, and assist companions in difficult circumstances. He can also be selective about the information he shares, particularly regarding his past and his connections to [[Worlds/Astodan/People/Graves Hellborne|Graves Hellborne]]. His accounts of enslavement and his creation by [[Worlds/Astodan/People/Sylas|Sylas]] reveal a troubled personal history. His support for [[Campaigns/Sands of Desolation/The Party/Isabelle|Isabelle]] demonstrates a willingness to draw upon that history to help her cause, though the full extent of his motives is not common party knowledge.

He wants to repay [[Thornwick]]’s assistance by helping him find his son. He empathizes with Waffles’s fear of being controlled, drawing upon his own experience, and encourages Jonks to turn his anger toward a meaningful goal rather than harm a sleeping companion. His guilt, protectiveness and fear of control are evidenced motives, not a complete history.

## Background & History

Damien and Arthur shared many experiences but were not interchangeable people. Damien recalls enslavement and being raised by [[Graves Hellborne]]; he reports that [[Sylas]] created him. The details of his creation, upbringing and suspected programming remain unclear; Damien suspects Graves’s involvement, not a confirmed method, creator of his soul or biological parent. Arthur was believed dead when Graves extracted him from the shared body; Damien and Soren survived and shared the prosthetic-legged body through Session 78, traveling with the Shadowfell group until its destruction. His earlier connection to Isabelle is established, but its full nature and private motivations are not common party knowledge.

## Relationships & Affiliations

Damien has a **possible association with** the [[Phantom Blades]]. In [[Blueberry Weary|Session 14]], the dark-haired shared body bore a red-stained guild emblem on its necklace and appeared familiar with Graves. Damien's control of the body in that scene and formal guild membership remain unconfirmed. Formal membership, role and current status are unknown.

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

**Session 12 (private introduction):** [[Diane]] and [[Weary]] met Damien; this does not establish a separate personal relationship with either or imply that the rest of the party knows about him.

Damien’s broader individual goals and affiliations remain incompletely established. His connection to Graves, reported creation by Sylas and support of Isabelle are documented above and in campaign history. His personal connections should be recorded here, not assigned to Arthur merely because they share a body.

## Campaign History & Knowledge

- **Session 2 (OOC retrospective):** Emily confirms Damien controlled the shared body when he fell unconscious; appearance follows the controlling personality in this custom historical mechanic. See [[Shared Body]].
> [!warning]- Sessions 2.5–3 — Billy disguise (retrospective)
> Mason confirms Billy killed [[Duke Ingrail]] and suspects Damien controlled the shared body in that guise. The individual in control remains unconfirmed; Billy was a disguise rather than an identity. See [[Shared Body]].

- **[[We Meet the Fox|Session 12]] — Private introduction:** Arthur explained that he and Damien were distinct consciousnesses sharing a body, changed his appearance to present Damien, and Damien briefly introduced himself before Arthur returned. Diane and Weary were present; broader party awareness is unconfirmed.
- **[[Blueberry Weary|Session 14]] — Possible appearance:** The shared body’s dark-haired appearance, red-stained Phantom Blades emblem and familiarity with Graves prompted the retrospective possibility of Damien’s presence; neither controller nor formal membership is confirmed.

- **[[Campaigns/Sands of Desolation/Session Journal/Free of the Sword|Free of the Sword]]:** Present with the group that investigated the Caldera obelisk; the figure of light was recovered after the structure was broken.
- **[[Campaigns/Sands of Desolation/Session Journal/A Soul of Light|A Soul of Light]]:** Scouted the crater rim while the companions planned a way down. Found a descent structure and communicated his observations.

- **[[Campaigns/Sands of Desolation/Session Journal/To the Infinidungeon!|To the Infinidungeon!]] (Session 28):** The shared body temporarily leaves the main company on a sidequest during the Infinite Mausoleum expedition. The player recalls Damien traveling with Thornwick through the Wastes to search for his son; see [[Reconstruction/Sands of Desolation/Batch Records/Batch 12 - Reconstruction Record#Source 11|Wastes expedition]]. Historical bodily presence is tracked on [[Shared Body]].

- **[[We Forget Consent]] (Session 43):** Rescues Thornwick with Ozzy. Recounts remembered enslavement and being raised by Graves; he suspects Graves was involved in programming him. Source, method and parentage are unconfirmed.

- **[[The Meetings Keep Dragon On]] (Session 45):** Invites Graves to the Helm summit and vouches for Isabelle; she publicly says he was present during her reign, helping win the Dominion’s support. Graves’s attendance does not establish New Phyrexia’s formal representation or Damien’s official delegation. See restricted testimony below.

- **[[Perserverance]] (Session 46):** Graves forcibly extracts Arthur, who is believed dead by his companions; Damien and Soren survive. Graves’s demand for his son does not identify which person or establish parentage.

- **[[Campaigns/Sands of Desolation/Session Journal/Perserverance|Perserverance]] (supplemental player evidence):** Graves shoots off the shared body’s leg, extracts Arthur with a chest device and knocks the survivors unconscious through pain. Isabelle must drag them to safety. They lose access to Arthur’s abilities. Emily recalls subsequent grief and reckless disregard for their own lives; specific later actions await reconstruction. A peg leg is seared onto the stump in S47; provider unknown.

> [!warning]- Session 45 — private testimony and player clarification
> Emily says Damien vouched for Isabelle out of guilt for killing her and destroying her empire. Exact mechanism, circumstances, agency and Isabelle’s knowledge are unverified; this was not necessarily disclosed in his public support. Graves privately beckoned Damien at the summit; Damien refused to approach and did not tell the others of his presence. Damien’s attraction to Thornwick is recorded in historical narrative; no reciprocity is established.

- **[[Campaigns/Sands of Desolation/Session Journal/Zach Dies Again|Zach Dies Again]] (Session 47):** The surviving shared-body occupants persuade Thornwick to redirect his destructive outburst toward a building. A replacement peg leg is seared onto the stump; provider unknown. Arthur remains believed dead at that checkpoint.

- **[[Campaigns/Sands of Desolation/Session Journal/When you mess with the Bean|When you mess with the Bean]] (Session 48):** Shared-body combat presence is supported by initiative and player recollection; independent actions not recovered.

- **[[Campaigns/Sands of Desolation/Session Journal/Lore Galore|Lore Galore]] (Session 52):** Suggests [[Worlds/Astodan/Places/Woods of Wonder|Woods of Wonder]] as the party’s destination without disclosing the reason. Tells [[Worlds/Astodan/People/Narci|Narci]] that [[Worlds/Astodan/People/Sylas|Sylas]] made him after learning of Sylas’s historical association with [[Worlds/Astodan/Organizations/Arcana Unleashed|Arcana Unleashed]]. The details of his creation remain unresolved.

- **[[Campaigns/Sands of Desolation/Session Journal/The Battle Rages On|The Battle Rages On]] (Session 54):** Banishes eleven creatures during the east-gate defense. The player believes this was a one-time occurrence; no permanent feature or spell mechanics established.

- **[[Campaigns/Sands of Desolation/Session Journal/Thornwick Fingered Gideon... TO DEATH!!!|Thornwick Fingered Gideon... TO DEATH!!!]] (Session 56):** Shared body likely present at the final battle (DM recollection); individual actions and control unknown.

- **[[We Go Under Mourn]] (Session 63):** Active consciousness when the Shadowfell expedition begins.

- **[[The Shadows Loom]] (Session 64):** Participates in the journey and discusses personal history during the night watches; both consciousnesses make Wisdom saves. Damien takes control during Jonks’s discussion of violence and encourages him to focus on his former master instead of a sleeping companion.

- **[[Castlevania]] (Session 65):** Uses Gaseous Form to enter the castle and seeks a safer route into the city from Frail Grim.

- **[[Waffles cries after a rock]] (Session 66):** Introduces himself, describes his accompanying shadow as an extension of himself rather than a separate familiar, explains the shared body alongside Soren, states their shared goal of killing [[Graves Hellborne]] and his commitment to Thornwick.

- **[[Rest in Embers]] (Session 67):** Finds surviving villagers at [[Ember's Rest]] and receives **3 [[Light Bomb|Light Bombs]]** for the expedition in the shared inventory; not a confirmed current possession.

- **[[Here comes Trouble, and make it Double]] (Session 72):** Removes parasites, assists injured companions and constructs Waffles’s leg braces.
- **[[Back from the Break!]] (Session 75):** Helps Thornwick plant and activate paired Light Bombs at the first spire.
- **[[Skull and Bones|Skull and Bones]] (Session 76; July 9, 2026):** Uses Reap on a defeated demilich identified as an iteration of Xerac; gains **Avoidance** (no damage on a successful saving throw for half damage; half damage on failure). A phylactery award is unconfirmed; Avoidance is a historical benefit, not a verified post-separation feature.

- **[[Quicky Licky Thornwicky]] (Session 78):** Attempts to aid the companions in the northern spire assault; he approaches unseen and is caught in the blast. The shared body is destroyed.

> [!note]- Private character knowledge — Damien
> Damien awakens in a furnished room, his missing leg restored, with an unidentified horrific being that calls him its best asset. He cannot hear Arthur or Soren. His precise location, current physical nature and individual mechanics remain unknown. The surviving party has not been shown to know these details.

## Shared Body

Historical physical and mechanical details are tracked in [[Shared Body]]. Personal history, agency, and relationships should be attributed to Damien here **only when supported by the evidence**, rather than duplicated automatically from Arthur.

> [!warning]- ✧ Reconstruction Provenance (OOC)
> The campaign note-taker confirms that Arthur and Damien are **two full people**, whose histories overlap extensively but not completely. They can share or dispute control of the same body. These broader facts are retrospective OOC context and were **not all disclosed to the party by Session 15**.
>
> Evidence: reconstructed [[We Meet the Fox|Session 12]] and its B22–B23 recording continuation, the original [[Blueberry Weary|Session 14]] note and subsequent recap, and the player's Batch 5 worldbuilding clarifications. The Session 14 Damien identification remains a hypothesis, not a fact.

**OOC character-build confirmation (Emily, November 2026):** Damien is a paladin using a **homebrewed modification of Unearthed Arcana's Oath of Treachery**. Emily corrected her initial recollection of “Trickery” to **Treachery**. The exact homebrew features have not been provided, and this does not identify the controller of the Session 14 New Phyrexia scene or the Session 26 Owlbear attack. Keep all three shared-body identities distinct.

After Session 46 the [[Shared Body]] survived with Damien and Soren; Arthur was believed dead after extraction in S46; see his own profile for private later developments. Do not attribute the other occupants’ histories to Arthur.

**Roster checkpoint:** Presumed Dead following S78, now **Missing (S89)** after Damien’s message to Diane reporting the trio imprisoned in the Pirate Kingdom. Exact site and independent confirmation remain unavailable. Shadowfell was the former group assignment and last party-known region; private awakening details remain restricted. Starting level **9** and final historical working level **17** at the destruction of the body in S78; race metadata is Changeling as confirmed by the campaign note-taker. Independent post-awakening mechanics, precise whereabouts and inventory remain unverified. See [[Shared Body]] for historical statistics.


### Unique Abilities

**Historical build (OOC):** Changeling Paladin, modified Oath of Treachery (homebrewed Unearthed Arcana); starting working 9, final historical working 17 with surviving shared body S78. Exact subclass rules and individual levels unknown.
- S54 banishes eleven creatures, reportedly one-time; not a repeatable fixed-target feature.
- S66 describes shadow as extension of self, not another familiar. S64 separate Wisdom saves show distinct minds, not verified sheet scores.
- S76 Reap on defeated demilich (Xerac iteration) granted **Avoidance**: no damage on successful save for half damage, half on failure. Phylactery award unconfirmed; no established post-separation persistence. Restricted recovery evidence below is not a verified current build.

Independent abilities and inventory remain unverified.

### Inventory

Independent inventory not yet verified. S67 three Light Bombs assigned to Damien in the shared Bag of Holding; two of six party bombs remain overall after S78, custodian unconfirmed. See [[Shared Body]] for former shared equipment; no assumption of continued possession.

> [!note]- Private character knowledge / reconstruction context
> [[A Voice in the Void]] (Session 80.5): Zayn tells Arthur that Damien and his brother are physically present but badly damaged and spiritually absent, and that Arthur is key to restoring them. This is Zayn’s account heard by Arthur, not independent confirmation of their state, nor either traveling party’s knowledge. Zayn also reports a past accident that nearly killed Damien and killed an unidentified woman, and an intervention by Sylas. The mechanism is unknown.

- **[[Krack a Lackin]] (Session 89):** Damien contacts Diane through her sending stone and reports that Arthur, Damien and Soren are imprisoned in the Pirate Kingdom. Requests rescue and secrecy; no reply to Diane’s follow-up. This is reported survival, not verified individual physical whereabouts.

## Additional Details



> [!warning]- Historical private testimony (October 2024)
> On October 5, 2024 Emily said that, as far as Damien knew then, none of his family was dead. This is dated private character belief, not a statement about all family members’ objective fates. Her October 1, 2024 description of off-table roleplay after separation includes retrieving equipment as an example; no specific retrieval outcome or chronology is established.

### Private recovery and captivity
> [!warning]- Restricted account (report dated December 14, 2026; play date unestablished)
> The December 14, 2026 player clarification establishes one patron, [[Intrix]], appearing in three forms tailored to Arthur, Damien and Soren. [[Quintex, the Unforgetting|Quintex]] is Intrix’s concealment alias, not another patron; not all manifestations have been identified. [[Iferit]] is a separate individual, not a second patron. Historical knowledge and independent class mechanics are not implied. See [[Reconstruction/Sands of Desolation/Grand Campaign Review/Private Encounter - The Trio in the Pirate Kingdom|restricted private encounter]].
>
> In [[The Unforgetting]], Quintex tells Soren another aspect is seeking information from Damien. Intrix explains that he reconstructed Damien and Soren’s mentally and spiritually dispersed souls. Memory recovery was part of this; both were fully reassembled when Intrix accidentally awakened Damien. Their pre-Xander identities are known to Intrix but undisclosed. Red Soren and green Damien alone entered Xander's body; Arthur’s origin remains unknown. The relation to Zayn's earlier private recall claim is not established.
>
> Damien awakens in a magical pod with his leg restored and a magical ankle monitor suppressing spellcasting. He and Soren converse freely; whether transformation or switching remains possible is untested. Their unnamed sister comforts him; Insight suggests she is also a prisoner, not complicit. Graves apologizes and justifies the restrictions, then presents a mechanical imitation of Arthur whose voice message was reportedly programmed by Zayn. Damien recognizes the deception because Intrix had told him Arthur was elsewhere. Their sister guides Damien through hidden passages to a viewpoint over the war room housing the true imprisoned Arthur; Intrix transmits the connection. Damien promises rescue; his sister later secretly removes his monitor. Escape, reunion, full restoration of powers, independent bodies and the sister’s exact identity are not established.
>
> The Omnomicon inquiry reports two separate wives of Graves, [[Sanica Priest]] and [[Evangeline Tempest]], with different reported histories. Neither wife is firmly identified as Soren’s mother, and the unnamed woman killed in the Sylas-related accident is not identified. Historical family beliefs are not objective fate or genealogy.

> [!warning]- December preliminary one-shot report (OOC)
> Emily reports an extensive conversation between Damien/[[Campaigns/Sands of Desolation/Other/Soren|Soren]] and [[Worlds/Astodan/People/Zayn Elrash|Zayn Elrash]]. She tentatively identifies “Wuflric” (owner renders Wulfric) as possibly Soren’s original name; not confirmed. She suspects [[Worlds/Astodan/People/Sylas|Sylas]] (text spelling Silas) is mind-controlling or swaying [[Worlds/Astodan/People/Graves Hellborne|Graves]]. The preliminary text did not settle speakers, chronology or knowledge; the fuller account is now recorded separately below. Do not establish a new alias, change parentage or resolve the trio’s origin. [[Reconstruction/Sands of Desolation/Sources/DM & Player Clarifications/2026-12 - Emily Preliminary One-Shot Texts.txt|Emily’s preliminary one-shot texts]].

> [!warning]- Session 91.5 — coin contact, conditioning and rescue leads (restricted)
> Damien activates the [[The Wanderer's Guide to the Multiverse/Languages/Druidic|Druidic]]-inscribed coin recovered from a memory and speaks through a mirror-like portal to Xander’s mother. She accepts him as her son and intends to come to help; she has not arrived. The earlier [[Campaigns/Sands of Desolation/Session Journal/The Unforgetting|The Unforgetting (Session 86.5)]] coin bore Xander in Druidic; the present recap does not restate its inscription/design. His unnamed sister’s mechanical spinal support malfunctions; he takes her to [[Worlds/Astodan/People/Zayn Elrash|Zayn]] for treatment using [[The Wanderer's Guide to the Multiverse/Spells/Sleep|Sleep]] as anesthesia. Outcome of the repair is unspecified.
>
> [[Worlds/Astodan/People/Zayn Elrash|Zayn]] privately explains historical Chosen and their burdens. Damien reports that certain words deprive him of control of his body and voices concern about hurting friends again. Zayn says [[Worlds/Astodan/People/Sylas|Sylas]] suggested this method before [[Worlds/Astodan/People/Graves Hellborne|Graves]] refused it; later application and the suspected chain are not confirmed. **Private possession:** Zayn provides Damien an unnamed clear cube, to place in a subdued Graves’s mouth. Emily later explains it is supposed to shut out other voices in Graves’s head and give clarity; no use or cure, effect on Damien/[[Campaigns/Sands of Desolation/Other/Soren|Soren]], duration, or mantle interaction established.
>
> Damien is told [[Campaigns/Sands of Desolation/Other/Arthur Morgan|Arthur]]’s construct can be disrupted with [[Campaigns/Sands of Desolation/Other/Beholder Piss|Beholder Piss]], allowing only Arthur to activate the internal ejection mechanism. The preliminary texts name it a Redeemer, but the fuller recap cannot recall the name. Damien is not documented to possess the required fluid, and neither traveling party has learned this rescue method. Exact family identities, personal origins and independent bodies remain unresolved; no shared-party knowledge or roster/status/inventory metadata is changed.
>
> *Sources: [[Campaigns/Sands of Desolation/Session Journal/The Weight of a Mantle|The Weight of a Mantle (Session 91.5)]]; [[Reconstruction/Sands of Desolation/Sources/DM & Player Clarifications/2026-12-29 - Emily Session 91.5 Follow-Up.txt|Emily’s December 29 follow-up]]; [[Reconstruction/Sands of Desolation/Sources/DM & Player Clarifications/2026-12 - Emily Preliminary One-Shot Texts.txt|Emily’s preliminary one-shot texts]].*
