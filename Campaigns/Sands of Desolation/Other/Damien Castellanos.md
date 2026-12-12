---
type: Other
date: 11-14-2026
campaign: Sands of Desolation
world: Astodan
class: '[[Paladin]]'
subclass: Modified Oath of Treachery (Unearthed Arcana; homebrew)
summary: Paladin created by Sylas according to his own account; survives in a shared body with Soren after Arthur’s death.
aliases:
- Damien
- Damian
affiliations: []
relations:
- person: '[[Campaigns/Sands of Desolation/The Party/Arthur Morgan|Arthur Morgan]]'
  type: Formerly shared physical body (Arthur died Session 46)
  certainty: Confirmed
- person: '[[Campaigns/Sands of Desolation/Other/Soren|Soren]]'
  type: Shares physical body
  certainty: Confirmed
- person: '[[Worlds/Astodan/People/Graves Hellborne|Graves Hellborne]]'
  type: Reported upbringing by Graves
  certainty: Historical character account; unverified
- person: '[[Thornwick]]'
  type: Companion; intends to repay assistance by helping find his son
  certainty: Confirmed (Session 66)
tags: []
---

# Damien Castellanos

> [!note] ✧ Supplemental Character Biography
> This is a separate person's biography, **not another party roster entry**. The shared body's existing mechanical and roster record remains at [[Campaigns/Sands of Desolation/The Party/Arthur Morgan|Arthur Morgan]].

## Overview

Damien is a **distinct person** who shares a single physical body with [[Campaigns/Sands of Desolation/The Party/Arthur Morgan|Arthur Morgan]]. During a private scene in [[We Meet the Fox|Session 12]], Arthur introduced Damien to [[Diane]] and [[Weary]]. The conversation did not establish how this arrangement began or whether the rest of the party knew.

> [!info] ✧ Character reference
> ![[z_Assets/Sands of Desolation/Damien - Character Portrait.png|240]]
> *Player-supplied artwork, December 2026. See [[Campaigns/Sands of Desolation/The Party/Arthur Morgan#Shared Body — Identity Reference|shared-body reference]]; no separate roster entry.*

## Description & Personality

Damien is a paladin and a distinct individual who inhabits the same shapeshifting body as [[Campaigns/Sands of Desolation/Other/Soren|Soren]], formerly shared with [[Campaigns/Sands of Desolation/The Party/Arthur Morgan|Arthur Morgan]]. The December 2026 player-supplied character reference depicts Damien with dark brown hair, a serious expression and dark adventuring attire. The shared body currently has a prosthetic leg.

Damien tends to be **resourceful, observant, and guarded**. He is willing to scout dangerous areas, infiltrate hostile locations, and assist companions in difficult circumstances. He can also be selective about the information he shares, particularly regarding his past and his connections to [[Worlds/Astodan/People/Graves Hellborne|Graves Hellborne]]. His accounts of enslavement and his creation by [[Worlds/Astodan/People/Sylas|Sylas]] reveal a troubled personal history. His support for [[Campaigns/Sands of Desolation/The Party/Isabelle|Isabelle]] demonstrates a willingness to draw upon that history to help her cause, though the full extent of his motives is not common party knowledge.

He wants to repay [[Thornwick]]’s assistance by helping him find his son. He empathizes with Waffles’s fear of being controlled, drawing upon his own experience.

## Background & History

Damien and Arthur shared many experiences but were not interchangeable people. Damien recalls enslavement and being raised by [[Graves Hellborne]]; he reports that [[Sylas]] created him. The details of his creation, upbringing and suspected programming remain unclear. Arthur died when Graves extracted him from the shared body; Damien and Soren survived and now share the body, which has a prosthetic leg. They travel with the Shadowfell group. His earlier connection to Isabelle is established, but its full nature and private motivations are not common party knowledge.

## Relationships & Motivations

```dataviewjs
const current = dv.current();
const relations = current.relations ?? [];

if (relations.length) {
    dv.table(
        ["Person", "Relationship", "Certainty"],
        relations.map(r => [
            r.person ?? "-",
            r.type ?? "Unknown",
            r.certainty ?? "Unknown"
        ])
    );
}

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

**Session 12 (private introduction):** [[Diane]] and [[Weary]] met Damien; this does not establish a separate personal relationship with either or imply that the rest of the party knows about him.

Damien’s broader individual goals and affiliations remain incompletely established. His connection to Graves, reported creation by Sylas and support of Isabelle are documented above and in campaign history. His personal connections should be recorded here, not assigned to Arthur merely because they share a body.

## Campaign History & Knowledge

- **[[We Meet the Fox|Session 12]] — Private introduction:** Arthur explained that he and Damien were distinct consciousnesses sharing a body, changed his appearance to present Damien, and Damien briefly introduced himself before Arthur returned. Diane and Weary were present; broader party awareness is unconfirmed.
- **[[Blueberry Weary|Session 14]] — Possible appearance:** Arthur's appearance and familiarity with the Pirate King prompted an OOC suspicion that Damien might have been present. Neither the original notes nor the surviving recap confirms this.

- **[[Campaigns/Sands of Desolation/Session Journal/Free of the Sword|Free of the Sword]]:** Present with the group that investigated the Caldera obelisk; the figure of light was recovered after the structure was broken.
- **[[Campaigns/Sands of Desolation/Session Journal/A Soul of Light|A Soul of Light]]:** Scouted the crater rim while the companions planned a way down. Found a descent structure and communicated his observations.

- **[[Campaigns/Sands of Desolation/Session Journal/To the Infinidungeon!|To the Infinidungeon!]] (Session 28):** The shared body temporarily leaves the main company on a sidequest during the Infinite Mausoleum expedition. The player recalls Damien traveling with Thornwick through the Wastes to search for his son; see [[Reconstruction/Sands of Desolation/Batch Records/Batch 12 - Reconstruction Record#Source 11|Wastes expedition]]. Roster status is tracked on [[Campaigns/Sands of Desolation/The Party/Arthur Morgan|Arthur Morgan]].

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
- **[[Session 80|Session 76]] (July 9, 2026):** Uses Reap on a defeated demilich identified as an iteration of Xerac; gains **Avoidance** (no damage on a successful saving throw for half damage; half damage on failure). A phylactery award is unconfirmed.

## Shared Body

The body and its party mechanics are tracked through [[Campaigns/Sands of Desolation/The Party/Arthur Morgan|Arthur's Party note]]. Personal history, agency, and relationships should be attributed to Damien here **only when supported by the evidence**, rather than duplicated automatically from Arthur.

> [!warning]- ✧ Reconstruction Provenance (OOC)
> The campaign note-taker confirms that Arthur and Damien are **two full people**, whose histories overlap extensively but not completely. They can share or dispute control of the same body. These broader facts are retrospective OOC context and were **not all disclosed to the party by Session 15**.
>
> Evidence: reconstructed [[We Meet the Fox|Session 12]] and its B22–B23 recording continuation, the original [[Blueberry Weary|Session 14]] note and subsequent recap, and the player's Batch 5 worldbuilding clarifications. The Session 14 Damien identification remains a hypothesis, not a fact.

**OOC character-build confirmation (Emily, November 2026):** Damien is a paladin using a **homebrewed modification of Unearthed Arcana's Oath of Treachery**. Emily corrected her initial recollection of “Trickery” to **Treachery**. The exact homebrew features have not been provided, and this does not identify the controller of the Session 14 New Phyrexia scene or the Session 26 Owlbear attack. Keep all three shared-body identities distinct.

After Session 46 the roster anchor continues to represent the surviving body; Arthur himself is dead. Do not attribute the other occupants’ histories to Arthur.
