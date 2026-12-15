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
  role: Member
  status: Unknown
  certainty: Suspected
relations:
- person: '[[Campaigns/Sands of Desolation/Other/Arthur Morgan|Arthur Morgan]]'
  type: Formerly shared physical body (Arthur extracted Session 46; believed dead at the time)
  certainty: Confirmed
- person: '[[Campaigns/Sands of Desolation/Other/Soren|Soren]]'
  type: Formerly shared physical body (destroyed Session 78)
  certainty: Confirmed
- person: '[[Worlds/Astodan/People/Graves Hellborne|Graves Hellborne]]'
  type: Reported upbringing by Graves
  certainty: Historical character account; unverified
- person: '[[Thornwick]]'
  type: Companion; intends to repay assistance by helping find his son
  certainty: Confirmed (Session 66)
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

He wants to repay [[Thornwick]]’s assistance by helping him find his son. He empathizes with Waffles’s fear of being controlled, drawing upon his own experience.

## Background & History

Damien and Arthur shared many experiences but were not interchangeable people. Damien recalls enslavement and being raised by [[Graves Hellborne]]; he reports that [[Sylas]] created him. The details of his creation, upbringing and suspected programming remain unclear. Arthur was believed dead when Graves extracted him from the shared body; Damien and Soren survived and shared the prosthetic-legged body through Session 78, traveling with the Shadowfell group until its destruction. His earlier connection to Isabelle is established, but its full nature and private motivations are not common party knowledge.

## Relationships & Affiliations

Damien is a **suspected member** of the [[Phantom Blades]]. In [[Blueberry Weary|Session 14]], the dark-haired shared body bore a red-stained guild emblem on its necklace and appeared familiar with Graves. Damien's control of the body in that scene and formal guild membership remain unconfirmed. His current membership status is unknown.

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

- **[[We Meet the Fox|Session 12]] — Private introduction:** Arthur explained that he and Damien were distinct consciousnesses sharing a body, changed his appearance to present Damien, and Damien briefly introduced himself before Arthur returned. Diane and Weary were present; broader party awareness is unconfirmed.
- **[[Blueberry Weary|Session 14]] — Possible appearance:** Arthur's appearance and familiarity with the Pirate King prompted an OOC suspicion that Damien might have been present. Neither the original notes nor the surviving recap confirms this.

- **[[Campaigns/Sands of Desolation/Session Journal/Free of the Sword|Free of the Sword]]:** Present with the group that investigated the Caldera obelisk; the figure of light was recovered after the structure was broken.
- **[[Campaigns/Sands of Desolation/Session Journal/A Soul of Light|A Soul of Light]]:** Scouted the crater rim while the companions planned a way down. Found a descent structure and communicated his observations.

- **[[Campaigns/Sands of Desolation/Session Journal/To the Infinidungeon!|To the Infinidungeon!]] (Session 28):** The shared body temporarily leaves the main company on a sidequest during the Infinite Mausoleum expedition. The player recalls Damien traveling with Thornwick through the Wastes to search for his son; see [[Reconstruction/Sands of Desolation/Batch Records/Batch 12 - Reconstruction Record#Source 11|Wastes expedition]]. Historical bodily presence is tracked on [[Shared Body]].

- **[[Campaigns/Sands of Desolation/Session Journal/We Forget Consent|We Forget Consent]] (Session 43):** Rescues Thornwick with Ozzy. Recounts remembered enslavement, being raised by [[Worlds/Astodan/People/Graves Hellborne|Graves Hellborne]], and mind-control programming likely attributable to Graves.

- **[[Campaigns/Sands of Desolation/Session Journal/The Meetings Keep Dragon On|The Meetings Keep Dragon On]] (Session 45):** Arranges Graves’s attendance and vouches for Isabelle through his historical connection to her reign. Exact nature of that connection is unknown.

- **[[Campaigns/Sands of Desolation/Session Journal/Perserverance|Perserverance]] (Session 46):** Arthur is killed within the shared body by Graves. Damien is not established dead. The initial player assumption that Graves demanded Damien as his son remains uncertain (OOC).

- **[[Campaigns/Sands of Desolation/Session Journal/Perserverance|Perserverance]] (supplemental player evidence):** Graves shoots off the shared body’s leg, extracts Arthur with a chest device and knocks the survivors unconscious through pain. Isabelle must drag them to safety. They lose access to Arthur’s abilities. Emily recalls subsequent grief and reckless disregard for their own lives; specific later actions await reconstruction. A prosthesis is obtained later, possibly Session 47; timing unverified.

- **[[Campaigns/Sands of Desolation/Session Journal/The Meetings Keep Dragon On|The Meetings Keep Dragon On]] (retrospective player insight):** Emily says Damien supported Isabelle out of guilt for killing her and destroying her empire. What he publicly disclosed at the summit is unverified; do not treat this as established party knowledge.

- **[[Campaigns/Sands of Desolation/Session Journal/Zach Dies Again|Zach Dies Again]] (Session 47):** The surviving shared-body occupants persuade Thornwick to redirect his destructive outburst toward a building. A replacement peg leg is seared onto the stump; provider unknown. Arthur remains dead.

- **[[Campaigns/Sands of Desolation/Session Journal/When you mess with the Bean|When you mess with the Bean]] (Session 48):** Shared-body combat presence is supported by initiative and player recollection; independent actions not recovered.

- **[[Campaigns/Sands of Desolation/Session Journal/Lore Galore|Lore Galore]] (Session 52):** Suggests [[Worlds/Astodan/Places/Woods of Wonder|Woods of Wonder]] as the party’s destination without disclosing the reason. Tells [[Worlds/Astodan/People/Narci|Narci]] that [[Worlds/Astodan/People/Sylas|Sylas]] made him after learning of Sylas’s historical association with [[Worlds/Astodan/Organizations/Arcana Unleashed|Arcana Unleashed]]. The details of his creation remain unresolved.

- **[[Campaigns/Sands of Desolation/Session Journal/The Battle Rages On|The Battle Rages On]] (Session 54):** Banishes eleven creatures during the east-gate defense. The player believes this was a one-time occurrence; no permanent feature or spell mechanics established.

- **[[Campaigns/Sands of Desolation/Session Journal/Thornwick Fingered Gideon... TO DEATH!!!|Thornwick Fingered Gideon... TO DEATH!!!]] (Session 56):** Shared body likely present at the final battle (DM recollection); individual actions and control unknown.

- **[[We Go Under Mourn]] (Session 63):** Active consciousness when the Shadowfell expedition begins.

- **[[The Shadows Loom]] (Session 64):** Participates in the journey and discusses personal history during the night watches; both consciousnesses make Wisdom saves.

- **[[Castlevania]] (Session 65):** Uses Gaseous Form to enter the castle and seeks a safer route into the city from Frail Grim.

- **[[Waffles cries after a rock]] (Session 66):** Introduces himself, explains the shared body alongside Soren, states their shared goal of killing [[Graves Hellborne]] and his commitment to Thornwick.

- **[[Rest in Embers]] (Session 67):** Finds surviving villagers at [[Ember's Rest]] and receives **3 [[Light Bomb|Light Bombs]]** for the expedition.

- **[[Here comes Trouble, and make it Double]] (Session 72):** Removes parasites, assists injured companions and constructs Waffles’s leg braces.
- **[[Back from the Break!]] (Session 75):** Helps Thornwick plant and activate paired Light Bombs at the first spire.
- **[[Skull and Bones|Skull and Bones]] (July 9, 2026):** Uses Reap on a defeated demilich identified as an iteration of Xerac; gains **Avoidance** (no damage on a successful saving throw for half damage; half damage on failure). A phylactery award is unconfirmed.

- **[[Quicky Licky Thornwicky]] (Session 78):** The shared body is destroyed during the northern spire assault.

> [!note]- Private character knowledge — Damien
> Damien awakens in a furnished room, his missing leg restored, with an unidentified horrific being that calls him its best asset. He cannot hear Arthur or Soren. His precise location, current physical nature and individual mechanics remain unknown. The surviving party has not been shown to know these details.

## Shared Body

Historical physical and mechanical details are tracked in [[Shared Body]]. Personal history, agency, and relationships should be attributed to Damien here **only when supported by the evidence**, rather than duplicated automatically from Arthur.

> [!warning]- ✧ Reconstruction Provenance (OOC)
> The campaign note-taker confirms that Arthur and Damien are **two full people**, whose histories overlap extensively but not completely. They can share or dispute control of the same body. These broader facts are retrospective OOC context and were **not all disclosed to the party by Session 15**.
>
> Evidence: reconstructed [[We Meet the Fox|Session 12]] and its B22–B23 recording continuation, the original [[Blueberry Weary|Session 14]] note and subsequent recap, and the player's Batch 5 worldbuilding clarifications. The Session 14 Damien identification remains a hypothesis, not a fact.

**OOC character-build confirmation (Emily, November 2026):** Damien is a paladin using a **homebrewed modification of Unearthed Arcana's Oath of Treachery**. Emily corrected her initial recollection of “Trickery” to **Treachery**. The exact homebrew features have not been provided, and this does not identify the controller of the Session 14 New Phyrexia scene or the Session 26 Owlbear attack. Keep all three shared-body identities distinct.

After Session 46 the [[Shared Body]] survived with Damien and Soren; Arthur was individually dead as of S46; see his own profile for private later developments. Do not attribute the other occupants’ histories to Arthur.

**Roster checkpoint:** Presumed Dead following S78, now **Missing (S89)** after Damien’s message to Diane reporting the trio imprisoned in the Pirate Kingdom. Exact site and independent confirmation remain unavailable. Shadowfell was the former group assignment and last party-known region; private awakening details remain restricted. Starting level **9** and final historical working level **17** at the destruction of the body in S78; race metadata is Changeling as confirmed by the campaign note-taker. Independent post-awakening mechanics, precise whereabouts and inventory remain unverified. See [[Shared Body]] for historical statistics.


### Unique Abilities

Independent abilities not yet verified.

### Inventory

Independent inventory not yet verified. See [[Shared Body]] for former shared equipment.

> [!note]- Private character knowledge / reconstruction context
> [[A Voice in the Void]] (Session 80.5): Zayn tells Arthur that Damien and his brother are physically present but badly damaged and spiritually absent, and that Arthur is key to restoring them. This is Zayn’s account heard by Arthur, not independent confirmation of their state, nor either traveling party’s knowledge. Zayn also reports a past accident that nearly killed Damien and killed an unidentified woman, and an intervention by Sylas. The mechanism is unknown.

- **[[Krack a Lackin]] (Session 89):** Damien contacts Diane through her sending stone and reports that Arthur, Damien and Soren are imprisoned in the Pirate Kingdom. Requests rescue and secrecy; no reply to Diane’s follow-up. This is reported survival, not verified individual physical whereabouts.

## Additional Details

> [!warning]- Private evidence — The Unforgetting
> In [[The Unforgetting]], Quintex reports another aspect is seeking information from Damien. The December 14 report supplies the later private account: Damien and Soren’s souls were reassembled by Intrix, their single shared patron; Damien awakened in a magical pod with his leg restored and an ankle monitor suppressing spellcasting. His sister secretly removes it after helping him find Arthur trapped in the construct. Whether Damien and Soren can transform is untested. See [[Reconstruction/Sands of Desolation/Grand Campaign Review/Private Encounter - The Trio in the Pirate Kingdom|restricted private encounter]]. The earlier Omnomicon inquiry into Graves’s wives remains separately reported.

> [!warning]- Stage 2 — restricted supplemental evidence
> Latest reported private circumstances: see [[Reconstruction/Sands of Desolation/Grand Campaign Review/Private Encounter - The Trio in the Pirate Kingdom|restricted private encounter]]. The trio share one patron, [[Intrix]], manifesting in three forms; the association is retrospective/restricted, not assumed party knowledge. As of S89 the exact Sending reports all three alive and imprisoned, and the approved status is Missing. The old shared body remains destroyed. Independent post-separation mechanics remain unknown.

> [!warning]- Historical private testimony (October 2024)
> On October 5, 2024 Emily said that, as far as Damien knew then, none of his family was dead. This is dated private character belief, not a statement about all family members’ objective fates. Her October 1, 2024 description of off-table roleplay after separation includes retrieving equipment as an example; no specific retrieval outcome or chronology is established.
