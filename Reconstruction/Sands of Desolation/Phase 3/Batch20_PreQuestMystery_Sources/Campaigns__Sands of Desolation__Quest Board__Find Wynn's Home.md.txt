---
type: Quest
subtype: Lore
priority: 2
questNum: 47
date: 04-15-2026
campaign: Sands of Desolation
world: Astodan
location: null
fc-calendar: Sands of Desolation
fc-date:
  year: 0
  month: 0
  day: 0
pixel-banner-flag-color: blue
fc-category: Quests
status: Active
reconstructionOriginalStatus: Completed
summary: Locate Wynn’s former Shadar-Kai village as an alternative source of assistance and possible route into the Shadowfell City of Brass; deferred in favor of Castle Ravenbrook.
tags: []
questGiver: '[[Narci]]'
assigned: '[[We Go Under Mourn]]'
people:
- '[[Narci]]'
- '[[Wynn]]'
- '[[Caspian]]'
places:
- '[[Shadowfell (Astodan)]]'
- '[[City of Brass (Shadowfell)]]'
organizations:
- '[[Shadar-Kai]]'
mysteries:
- '[[Wynn''s Curse and Exile]]'
party: Shadowfell
---
### [[Find Wynn's Home]]

> [!fas-infobox|right no-title] Quest Overview
> ## ✧ Quest Overview ✧
>
> *`=this.summary`*
>
> > [!blank]
> > **Completed:** `INPUT[toggle(offValue(Active), onValue(Completed)):status]`
> >
> > **Mission Type:** `INPUT[inlineSelect(option(Lore), option(Errand/Shopping), option(Fetch), option(Delivery), option(Infiltration), option(Investigation), option(Survival), option(Other)):subtype]`
> >
> > **Priority:** `INPUT[inlineSelect(option(1, Urgent and Important), option(2, Important), option(3, Urgent/Scheduled), option(4, Side Quest), option(5, Neutral)):priority]`
>
> > [!blank|brown]
> > **Quest Giver:** `=this.questGiver`
> >
> > **Assigned:** `=this.assigned`
> >
> > **Party:** `=this.party`
> >
> > **Quest #:** `=this.questNum`

#### Overview

Narci identifies Wynn’s former community as a possible source of help. Wynn wishes to visit his family and proposes going there first. The party chooses Castle Ravenbrook, leaving the village as an available alternative; no visit is established by Session 65.


#### Progression

- [ ] Locate and reach Wynn’s former village
- [ ] Determine whether the community can assist the party in entering the city


#### Developments

- **[[We Go Under Mourn]] (Session 63):** Wynn describes the village and suggests visiting; Caspian wins the contest deciding the castle route.
- **[[The Shadows Loom]] (Session 64):** Village remains an alternative if the castle cannot help.
- **[[Castlevania]] (Session 65):** The party discusses traveling north to the village or entering the city. Frail provides a possible city route; the village remains unvisited.


#### Rewards

Potential assistance or route into the city, not guaranteed; opportunity for Wynn to seek his family.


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
