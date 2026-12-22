---
type: Quest
subtype: Neutralization
priority: 2
questNum: 27
date: 05-01-2026
campaign: Sands of Desolation
world: Astodan
fc-calendar: Sands of Desolation
gameDate: Not set
pixel-banner-flag-color: blue
fc-category: Quests
status: Active
reconstructionOriginalStatus: Active
summary: Address the hellish pit reported in the Dwarven Forge; second agreed regional objective.
tags: []
questGiver: '[[Queen Isabel]]'
assigned: '[[What Goes Up, Must Come Down]]'
people: []
places:
- '[[Dwarven Forge]]'
- '[[Hell Pit]]'
organizations: []
mysteries: []
party: Material Plane
aliases: []
---
### [[Defeat the Hell Pit]]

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

Queen Isabel reports that a hellish pit opened in the [[Dwarven Forge]] after the party’s prior visit. The adventurers agree to address this after the Necropolis.

#### Progression

- [ ] Travel to the Dwarven Forge
- [ ] Investigate the pit and its threat
- [ ] Stop or contain the threat

#### Developments

- **[[What Goes Up, Must Come Down]] (Session 70):** The queen reports the pit and the party adopts it as the second objective.

- **[[Old Friends, New Allies]] (Session 79):** The queen reports Dwarven Forge assistance against the undead. This does not establish investigation or defeat of the hellish pit.

**S90 checkpoint:** No party visit to investigate the reported pit or fulfillment of this objective is established after its assignment. The reported pit in the Dwarven Forge is distinct from the Luciferian Caldera and the Necropolis Great Pit; no causal identity is established. Retain Important priority and second position in the agreed regional sequence.

> [!warning]- Session 91 supplemental evidence (OOC)
> The former [[Worlds/Astodan/Places/The Demon Royale|The Demon Royale]] now contains an infernal planar breach; Dwarven Forge is fighting demons and undead on opposing fronts. Potential relevance to the reported Hell Pit, but equivalence, access and objective completion are not confirmed. No party visit in S91.
>
> *Source: [[Reconstruction/Sands of Desolation/Live Session Records/Session 91 - Reconstruction Record|Session 91 reconstruction record]].*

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
