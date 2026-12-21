---
type: Quest
subtype: Delivery
priority: 5
questNum: 6
date: 11-19-2026
campaign: Sands of Desolation
world: Astodan
fc-calendar: Sands of Desolation
gameDate: Not set
pixel-banner-flag-color: blue
fc-category: Quests
status: Active
summary: "Both halves were recovered and joined; the engine was stolen in S57. Queen Isabel was reportedly informed in S71. Delivery is on hold pending recovery."
tags: []
questGiver: '[[Queen Isabel]]'
assigned: null
people:
- '[[Narci]]'
- '[[Queen Isabel]]'
- '[[Biara]]'
places:
- '[[Isabel''s Castle]]'
- '[[Griffin Empire]]'
- '[[Luciferian Caldera]]'
- '[[Gaia''s Cradle]]'
organizations: []
mysteries:
- '[[The Hemisphere of Gideon]]'
- '[[The Rejuvenation Engine''s Potential]]'
- '[[Queen Isabel''s Transformation]]'
party: Shared
aliases: []
---
### [[Deliver the Hemispheres to Queen Isabel]]

> [!fas-infobox|right no-title] Quest Overview
> ## ✧ Quest Overview ✧
>
> *`=this.summary`*
>
> > [!blank]
> > **Completed:** `INPUT[toggle(offValue(Active), onValue(Completed)):status]`
> >
> > **Mission Type:** `INPUT[inlineSelect(option(Crafting), option(Delivery), option(Diplomacy), option(Errand/Shopping), option(Fetch), option(Infiltration), option(Investigation), option(Lore), option(Neutralization), option(Rescue), option(Restoration), option(Survival), option(Other)):subtype]`
> >
> > **Priority:** `INPUT[inlineSelect(option(1, Time-Critical), option(2, Important), option(3, Scheduled), option(4, Side Quest), option(5, Neutral)):priority]`
>
> > [!blank|brown]
> > **Quest Giver:** `=choice(none(this.questGiver), "—", this.questGiver)`
> >
> > **Assigned:** `=this.assigned`
> >
> > **Party:** `=this.party`
> >
> > **Quest #:** `=this.questNum`
> >
> > **Aliases:** `INPUT[inlineList:aliases]`

#### Overview

[[Queen Isabel]] originally commissioned the party to investigate two places for artifacts or magic that might help resist [[The Wastes|the Wastes]]. Those two retrieval missions are tracked separately:

- [[Find the Hidden Relic in the Towers (1 of 2)]] — recovered the first, draining hemisphere from [[Gideon]] in Session 5
- [[Find the Hidden Relic in the Caldera (2 of 2)]] — the complementary hemisphere is recovered after the Sovereign's defeat in [[Sovereign Fight Part 2]]

The new objective is to **bring the recovered hemispheres back to Queen Isabel at [[Isabel's Castle|her castle]] in the [[Griffin Empire]]** and report the results. This is a follow-up to the original assignment, **not evidence that Queen Isabel issued a separate recorded commission**. The hemispheres were held separately after the Session-26 recovery and still separate at the end of Session 27, but **joined by Session 28**. The player recalls they remained joined afterward, without confirming that separating them was impossible.

#### Progression

- [x] Recover the draining hemisphere from the Towers (Session 5)
- [x] Recover the complementary hemisphere from the Caldera (recovered by Session 26; Zach's notes and Session 27 recap)
- [x] Return to [[Isabel's Castle]] in the [[Griffin Empire]] (without the stolen relics)
- [x] Report the loss to the genuine Queen Isabel (Ben’s qualified recollection)
- [ ] Present the recovered hemispheres to [[Queen Isabel]]

#### Developments


- **Session 1 — [[It Begins...]]:** Queen Isabel assigned the party to investigate the Towers and the Caldera for possible means to oppose the Wastes. No separate delivery scene or formal delivery quest was assigned then.
- **Session 5:** First, draining hemisphere recovered from Gideon; the Towers retrieval is complete.
- **Sessions 22–24:** The party still sought the life-associated hemisphere in the Caldera. **No second-hemisphere recovery or return journey is shown by the end of Session 24.**
- **[[Sovereign Fight Part 2]] (Session 26):** The life-associated hemisphere is recovered after the Sovereign's defeat; both halves are in party custody.
- **[[Leaving the Battlefield]] (Session 27):** The company escapes with the hemispheres **still separate** after an unsuccessful, dangerous attempt by Jonks to join them.
- **[[To the Infinidungeon!]] (Session 28):** The hemispheres are now joined. Who assembled them, the permanence of the joining, and their power remain unconfirmed. The party **has not returned them to Queen Isabel** by the end of Session 28.

- **[[Lore Galore]] (Session 52):** Narci says she has communicated with Queen Isabel and that a group is traveling toward Gaia’s Cradle. The joined [[Rejuvenation Engine]] is transferred to an elemental attendant for intended safekeeping at the Tree of Life. The delivery to the queen is not completed, and no release from the original assignment is established. Keep Active.

- **[[The Gay Clicker]] (Session 57):** The combined orb is stolen by a four-armed skeletal figure, retrospectively identified as Skeletor, before delivery. Narci’s explanation casts doubt on the original mission; delivery is on hold, neither completed nor formally abandoned. See [[Recover or Destroy the Orb]].

- **[[Hit the Ground Running]] (Session 68):** The party reaches the castle but the orb is still missing; [[Biara]] is exposed as the impostor. Neither possession of the relics nor delivery to the genuine queen is established. Remains Active but on hold.

- **[[What Goes Up, Must Come Down]] (Session 70):** The genuine queen is freed. No orb delivery occurs.
- **[[Telephone with Emily (Missed Session)]] (Session 71):** Ben later recalls with some confidence that Isabelle reported the encounter with Skeletor and the theft; Isabel regarded the loss as serious and wanted the orbs back. No explicit cancellation, delivery or release from the objective is established. Retain Active/on hold, priority 5. [[Recover or Destroy the Orb]] tracks the current recovery-or-destruction objective separately.

**S90 checkpoint:** The assembled engine must be recovered for the physical delivery goal to be possible. If [[Recover or Destroy the Orb]] instead ends in destruction, reassess Q006 with the owner; destruction is not successful delivery. Queen Isabel is the source of the original retrieval instructions, not an independently established delivery commission. No current custody or release from the objective is established.

#### Rewards

No reward for delivery is established by the evidence currently reviewed. The relics' potential role against the Wastes remains an unresolved question.

#### Related Entities
```dataviewjs
const quest = dv.current();

// Convert metadata values into clickable links.
function resolveLink(value) {
    if (!value) return null;

    if (value.path) return value;

    const parsed = dv.parse(String(value));

    return parsed?.path ? parsed : null;
}

// Build the People table, including the quest giver.
const people = new Map();

if (quest.questGiver) {
    const giver = resolveLink(quest.questGiver);

    if (giver) {
        people.set(giver.path, {
            link: giver,
            role: "Quest Giver"
        });
    }
}

for (const value of quest.people ?? []) {
    const person = resolveLink(value);
    if (!person) continue;

    if (!people.has(person.path)) {
        people.set(person.path, {
            link: person,
            role: "Involved"
        });
    }
}

if (people.size) {
    dv.header(5, "People");

    dv.table(
        ["Person", "Involvement"],
        [...people.values()].map(p => [
            p.link,
            p.role
        ])
    );
}

// Display other significantly involved entities.
const categories = [
    ["Places", quest.places],
    ["Organizations", quest.organizations],
    ["Mysteries", quest.mysteries]
];

for (const [heading, values] of categories) {

    // Normalize Dataview arrays, regular arrays,
    // and individual values into a standard array.
    const items = values == null
        ? []
        : Array.isArray(values)
            ? values
            : typeof values.array === "function"
                ? values.array()
                : [values];

    const links = items
        .map(resolveLink)
        .filter(Boolean);

    if (links.length) {
        dv.header(5, heading);
        dv.list(links);
    }
}
```

#### Additional Details

> [!info]- Reconstruction provenance (OOC)
> The recovery is now anchored to [[Sovereign Fight Part 2]] (Session 26), with assembled engine documented by [[To the Infinidungeon!]] (Session 28). `status: Active` reflects the outstanding delivery goal, not an earlier completion. `assigned: null` remains deliberate: no specific separate delivery commissioning scene is established. Keep this separate from **Return Queen Isabel**, which concerns restoring her to the throne in a distinct storyline.
