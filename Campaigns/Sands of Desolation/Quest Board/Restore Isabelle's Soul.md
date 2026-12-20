---
type: Quest
subtype: Fetch
priority: 5
questNum: 9
date: 12-08-2026
campaign: Sands of Desolation
world: Astodan
fc-calendar: Sands of Desolation
gameDate: Not set
pixel-banner-flag-color: blue
fc-category: Quests
status: Active
summary: "Three of four soul fragments recovered; the final fragment remains missing. Isabelle's personal objective is on hold for the traveling party following her S79 departure."
tags: []
questGiver: []
assigned: null
people:
- '[[Isabelle]]'
places: []
organizations: []
mysteries:
- '[[Falatir''s Search]]'
aliases: []
---
### [[Restore Isabelle's Soul]]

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

Isabelle’s soul remains incomplete. Three of four fragments have been recovered; the objective is to obtain the last fragment and complete her restoration. Narci's restoration of Isabelle's memories is distinct from soul restoration. Isabelle left the traveling party in S79; this is now an unresolved personal objective rather than a current party assignment. This is distinct from determining Falatir’s fate.

#### Progression

- [x] Original card recovered
- [x] Fragment obtained from Xerac
- [x] Fragment recovered from the Sovereign
- [ ] Locate and recover the fourth fragment
- [ ] Complete Isabelle’s restoration

#### Developments

- **[[We Give a Celestial a Piss Kink]] (Session 4):** A fragment is obtained from Xerac.
- **Session 19:** Narci restores memories, not the missing soul.
- **[[Leaving the Battlefield]] (Session 27):** Third fragment recovered from the Sovereign in the Caldera.
- **Session 52 — [[Lore Galore]]:** Table clarification establishes three of four fragments recovered. Earlier Fox testimony of two of five is preserved in the related mystery.

- **[[Old Friends, New Allies]] (Session 79):** Isabelle retires from the traveling party and returns to Sirvana. No abandonment of her personal goal, recovery of the last fragment or renewed commitment by either party is established. Retain Active/on hold, Neutral, with no current party assignment.

#### Rewards

No external reward established.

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
> Self-directed objective confirmed or approved by the player on December 8, 2026, at the Session 52 reconstruction checkpoint. Exact formal assignment not recorded; no NPC quest giver or assignment date inferred. Quest number reflects registration in the reconstructed board, not the original date of discovery.
