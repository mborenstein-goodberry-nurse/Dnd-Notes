---
type: Quest
subtype: Other
priority: 2
questNum: 28
date: 05-01-2026
campaign: Sands of Desolation
world: Astodan
fc-calendar: Sands of Desolation
gameDate: Not set
pixel-banner-flag-color: blue
fc-category: Quests
status: Active
reconstructionOriginalStatus: Active
summary: Investigate and address the reported turmoil in Astofen; third agreed regional objective.
tags: []
questGiver: '[[Queen Isabel]]'
assigned: '[[What Goes Up, Must Come Down]]'
people: 
- "[[Alathrax]]"
places:
- '[[Astofen]]'
organizations: []
mysteries:
- '[[The Receding Seas of Astofen]]'
party: Material Plane
aliases:
- Save Astrofen
---
### [[Save Astofen]]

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

Queen Isabel reports that [[Astofen]] is in deep turmoil. The adventurers agree to address it after the Necropolis and Hell Pit. The previously reported receding seas may be relevant, but their connection is not established.

#### Progression

- [ ] Travel to Astofen
- [ ] Determine the nature of the turmoil
- [ ] Address the threat

#### Developments

- **Session 58:** Receding seas in Astofen are reported. Their cause and connection to the later turmoil are unknown.
- **[[Diamonds are a Girl's Best Friend]] (Session 59):** Alathrax departs on his mission to Astofen in response to a divine summons, planning to swim toward the whirlpool near the Dwarven Forge. His undertaking is distinct from the party’s later regional assignment; its precise ritual and effectiveness are unverified.
- **[[What Goes Up, Must Come Down]] (Session 70):** The queen reports turmoil and the party adopts Astofen as its third objective.

**S90 checkpoint:** No party expedition to Astofen under this assignment is established. The receding seas, Alathrax’s summons and turmoil may be relevant, but their relationship, cause and resolution are not confirmed. Retain Important priority and third position in the agreed sequence.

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
