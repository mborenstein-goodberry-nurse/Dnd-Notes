---
type: Other
date: 11-15-2026
campaign: Sands of Desolation
world: Astodan
class: '[[Paladin]]'
subclass: '[[Oathbreaker]]'
summary: Oathbreaker paladin sharing a body with Damien after Arthur’s death; regards Sprout as his adopted child.
aliases:
- Soren Hellborne
affiliations: []
relations:
- person: '[[Campaigns/Sands of Desolation/The Party/Arthur Morgan|Arthur Morgan]]'
  type: Formerly shared physical body (Arthur died Session 46)
  certainty: Confirmed
- person: '[[Campaigns/Sands of Desolation/Other/Damien Castellanos|Damien Castellanos]]'
  type: Shares physical body
  certainty: Confirmed
- person: '[[Worlds/Astodan/People/Sprout|Sprout]]'
  type: Adopted companion
  certainty: Soren testimony (Session 50)
tags: []
---

# Soren

> [!note] ✧ Supplemental Character Biography
> This is a **separate person's biography**, not another Party Member or NPC roster entry. The shared body's mechanical and party record remains at [[Campaigns/Sands of Desolation/The Party/Arthur Morgan|Arthur Morgan]], as it does for [[Campaigns/Sands of Desolation/Other/Damien Castellanos|Damien Castellanos]].

## Overview

Soren is a **third distinct person** sharing one physical body with [[Campaigns/Sands of Desolation/The Party/Arthur Morgan|Arthur Morgan]] and [[Campaigns/Sands of Desolation/Other/Damien Castellanos|Damien Castellanos]]. The player describes this as Arthur's **DID system**. All three should be treated as distinct individuals with their own agency; the existence of a shared body does not make their thoughts, decisions, personal histories, or relationships interchangeable.

Soren's first **significant identified involvement** in the reconstructed campaign chronology relates to events in [[Session of Nat 20s|Session 17]]. The later DM recollection establishes a confession to certain original party members; the exact timing of that conversation is unverified.

> [!info] ✧ Character reference
> ![[z_Assets/Sands of Desolation/Soren - Character Portrait.png|240]]
> *Player-supplied artwork, December 2026. See [[Campaigns/Sands of Desolation/The Party/Arthur Morgan#Shared Body — Identity Reference|shared-body reference]]; no separate roster entry.*

## Description & Personality

Soren is a paladin and a distinct individual who inhabits the same shapeshifting body as [[Campaigns/Sands of Desolation/Other/Damien Castellanos|Damien Castellanos]], formerly shared with [[Campaigns/Sands of Desolation/The Party/Arthur Morgan|Arthur Morgan]]. The December 2026 player-supplied character reference depicts Soren with red hair, red eyes and dark adventuring attire. The shared body currently has a prosthetic leg; the scarred, red-haired, red-eyed fighter seen in the vision of the devastated settlement is not confirmed to represent his usual form.

Soren has a **direct, irreverent, and forceful** manner. He is willing to resort to extreme violence, and his confession regarding the devastated Outskirts settlement demonstrates the severity of which he is capable. Yet he also displays attachment and concern for others: he has aided companions in danger and regards [[Worlds/Astodan/People/Sprout|Sprout]] as his adopted child following Arthur's death. His fierce attachment to those he cares about exists alongside his capacity for destructive behavior. The full nature of his personal allegiances and motivations remains incompletely understood by the party.

## Background & History

How the shared-body arrangement began remains unknown. Soren confessed responsibility for the devastated Outskirts settlement; the circumstances are recorded in Campaign History & Knowledge. After Graves extracted Arthur, Soren and Damien survived in the shared body and received a prosthetic leg. Soren regards Sprout as his adopted child. The surviving occupants now travel with the Shadowfell group. The legacy label **“Soren Hellborne”** is preserved for link compatibility; its use as a definitive surname remains unconfirmed.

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

Soren’s relationship with Sprout and shared-body relationship with Damien are established; his patron identity, broader allegiances and long-term goals remain unresolved. No personal animosity or general behavioral profile is inferred from a single retrospective account of violence.

## Campaign History & Knowledge

- **[[Session of Nat 20s|Session 17]] — Devastated Outskirts orc settlement:** The party encountered the aftermath of an exceptionally violent attack. The player confirms **Soren** as responsible; Wiley later recalled **Soren confessed** about the massacre to **Diane, Grayson, Thornwick and Weary**. The timing of the confession relative to the recorded investigation and any other witnesses are not established. Preserve the earlier investigative uncertainty until the confession in the chronology.

- **[[Campaigns/Sands of Desolation/Session Journal/Leaving the Battlefield|Leaving the Battlefield]] (Session 27 — likely identification):** The recording names Soren in connection with a summoned-gauntlet counterattack after Jonks tries to seize an engine hemisphere. Jonks is knocked unconscious; the shared body later helps stabilize him. The player considers Soren the likely actor given the violence and gauntlet, but exact moments of control are unverified.

- **[[Campaigns/Sands of Desolation/Session Journal/To the Infinidungeon!|To the Infinidungeon!]] (Session 28):** The shared body temporarily leaves the main company on a sidequest during the Infinite Mausoleum expedition. The individual in control and the details of the sidequest are unknown. Roster status is tracked on [[Campaigns/Sands of Desolation/The Party/Arthur Morgan|Arthur Morgan]].

- **[[Campaigns/Sands of Desolation/Session Journal/We Forget Consent|We Forget Consent]] (Session 43):** Encounters [[Worlds/Astodan/People/Intrix|Intrix]], who addresses the collective as a weapon unaware of its nature. Exact patron identity is not established.

- **[[Campaigns/Sands of Desolation/Session Journal/Perserverance|Perserverance]] (Session 46):** Arthur dies within the shared body. Soren is not established dead.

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

## Shared Body

Arthur's [[Campaigns/Sands of Desolation/The Party/Arthur Morgan|Party Member note]] carries the shared body's status, class, level, equipment, and other roster details. Soren's distinct agency and personal experiences belong in this supplemental biography when supported by evidence. Soren does not receive a separate party roster entry.

> [!warning]- ✧ Reconstruction Provenance (OOC spoilers)
> The campaign note-taker confirms **Soren committed the massacre**, and later clarified that the speaker Wiley remembered confessing was Soren. Wiley remembers the confession being heard by Diane, Grayson, Thornwick and Weary, but is unsure of additional witnesses or exactly when it happened. Therefore it is **not purely OOC knowledge**; do not assert that every party member knew before the confession.
>
> The note-taker **tentatively** remembers that Soren encountered someone being bullied and responded with disproportionate violence. Who was involved, the precise circumstances, and whether this was the complete motive are unknown. Do not attribute details to Soren beyond that qualified recollection.
>
> Sources: original [[Session of Nat 20s|Session 17]] journal, Zach's two handwritten pages dated January 31, 2025, and the note-taker's Batch 6 clarification. The session's vision of a scarred, red-eyed, red-haired fist fighter describes what the party perceived, **not a confirmed baseline description of Soren**. The legacy name “Soren Hellborne” needs confirmation before treating Hellborne as an established surname.

**OOC character-build confirmation (Emily, November 2026):** Soren is an **Oathbreaker paladin**. This identifies his subclass, not the controller or motive in any particular earlier scene.

- **[[Campaigns/Sands of Desolation/Session Journal/Burn that shit|Burn that shit]] (Session 38):** Approaches the riot, picks up Diane following Thrax’s roar and experiences inability to lie during Wild Magic.

- **[[Campaigns/Sands of Desolation/Session Journal/Highlander Rules|Highlander Rules]] (Session 40):** Shared-body presence supported by player recollection; control of individual scenes not established.

Arthur is individually dead as of Session 46; the shared-body anchor remains active for surviving occupants.

- **[[Campaigns/Sands of Desolation/Session Journal/Code Names for Gay Sex|Code Names for Gay Sex]] (Session 50):** Helps dislodge the engine from the burning coach, then leaves with [[Worlds/Astodan/People/Sprout|Sprout]], whom he says he adopted after Arthur’s death. **Private encounter:** his unnamed patron calls him a child of change, warns of a force approaching along Dragon Pass and directs him via Guildscape toward [[Worlds/Astodan/Places/Woods of Wonder|Woods of Wonder]]. Mentions Havoc, Withengar (transcription matches existing name) and Solaris (unverified). Soren seeks Arthur’s return and the Pirate King’s death. The patron asks him not to reveal the source of the information; party does not know its identity.

- **[[Campaigns/Sands of Desolation/Session Journal/Pong Lenis|Pong Lenis]] (Session 51):** Probably the companion hunting near the forest (player recollection); speaker attribution uncertain. No connection established between the observed ordinary fox and the Fox entity.

- **[[Campaigns/Sands of Desolation/Session Journal/Lore Galore|Lore Galore]] (Session 52):** Surviving shared-body roster advances with the party; Damien is the identified speaker in the discussion with Narci. Do not attribute all shared-body actions or knowledge to Soren independently.

## Additional Details
> [!warning]- ✧ Session 21 possible appearance — unconfirmed
> Zach's note uses "third personality" during [[Campaigns/Sands of Desolation/Session Journal/A Mound of Flesh|A Mound of Flesh]], and the player believes **Soren** would be the explanation if someone other than Arthur and Damien was involved. No independent recording or in-character introduction confirms Soren appeared at that moment. Do **not** assign his actions or motives based on this uncertain scene.
