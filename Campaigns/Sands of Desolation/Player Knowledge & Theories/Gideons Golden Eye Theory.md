---
type: Player Knowledge
date: 11-06-2026
campaign: Sands of Desolation
world: Astodan
knowledgeType: Player Theory
status: Unconfirmed
characterKnowledge: Diane witnessed the eye; Gideon's involvement is player inference
summary: The small golden eye visible only to Diane may have been a spying device or manifestation operated by Gideon the Judge.
people:
  - "[[Diane]]"
  - "[[Gideon]]"
organizations: []
places:
  - "[[Tower of Icarus]]"
quests: []
mysteries:
  - "[[The Golden Eye of Icarus]]"
sessions:
  - "[[Battle for the Bulge]]"
tags: []
aliases: []
subtype: Theory
---
# Gideon's Golden Eye Theory

> [!fas-infobox|right] ✧ Player Knowledge
> **Type:** `=this.knowledgeType`
>
> **Status:** `INPUT[inlineSelect(option(Unconfirmed), option(Partially Confirmed), option(Confirmed), option(Refuted), option(Superseded)):status]`
>
> **Character Knowledge:** `=this.characterKnowledge`
>
> *`=this.summary`*
>
> **Aliases:** `INPUT[inlineList:aliases]`

> [!warning] ✧ Player knowledge — not shared party canon
> Diane's observation is historical evidence; identifying its controller is a hypothesis. Do not treat the player's confidence as a party discovery.

## The Theory

The golden eye trailing the party through the [[Worlds/Astodan/Places/Tower of Icarus|Towers of Icarus]] was probably a watcher controlled by, created by, or otherwise acting for [[Worlds/Astodan/People/Gideon|Gideon the Judge]]. It need not have been literally his own eye.

## Evidence & Reasoning

- [[Campaigns/Sands of Desolation/The Party/Diane|Diane]] alone noticed the eye moving and tracking the party's progress.
- The eye withdrew toward a concealed hatch beside the passage to Gideon's throne chamber.
- Gideon subsequently confronted the intruders as the tower's apparent guardian, providing a plausible reason to surveil them.

## Alternative Explanations

- The eye could have been a separate magical sentinel, not under Gideon's direct control.
- Another being might have been observing the party.
- The eye's nature and Diane's unusual ability to perceive it remain unexplained.

## Knowledge Boundary

**Plausible player inference, not established canon or party knowledge.** Neither the provided B08 recording nor the historical journal explicitly identifies the eye as Gideon's. Keep [[Campaigns/Sands of Desolation/Mysteries/The Golden Eye of Icarus|the mystery]] unresolved until later in-world evidence confirms or refutes it.

## Evidence Log

- **Session 5 (B08, high confidence):** Diane sees the eye; it retreats near the chamber where Gideon is encountered. The retrospective 2026-11-08 player review places B08 in Session 5, though no independent recording date establishes the boundary.
- **Player retrospective (2026-11-06):** proposed the Gideon connection as a strong but unconfirmed hunch.

- **Player retrospective (2026-12-13):** Mason estimates 90% certainty that the eye was Gideon’s; no new independent in-world corroboration. Status remains Unconfirmed. Do not attribute subsequent surveillance to Gideon on this basis.

## Evidence assessment — historical cutoff

**Unconfirmed.** Mason's approximately 90% confidence is an attributed recollection, not a calculated probability or independent identification. Gideon's later return, alliance with the Sovereign and death in [[Thornwick Fingered Gideon... TO DEATH!!!]] (S56) do not establish that he controlled the Session 5 eye. They also do not establish the identity of observers after S5. Distinguish the separate ongoing investigation [[Who Is Scrying on the Party]] and other reported pursuers; no common observer is proven. Retain [[The Golden Eye of Icarus]] as Unresolved.

See [[Lore and Knowledge Continuity Register]] for the knowledge boundary and review disposition.

## Related Entities

```dataviewjs
const current = dv.current();
const groups = [
    ["People", current.people],
    ["Organizations", current.organizations],
    ["Places", current.places],
    ["Quests", current.quests],
    ["Mysteries", current.mysteries],
    ["Sessions", current.sessions]
];
for (const [label, values] of groups) {
    const items = values == null ? [] : Array.isArray(values) ? values :
        typeof values.array === "function" ? values.array() : [values];
    const links = items.map(v => v?.path ? v : dv.parse(String(v))).filter(v => v?.path);
    if (links.length) {
        dv.header(3, label);
        dv.list(links);
    }
}
```
