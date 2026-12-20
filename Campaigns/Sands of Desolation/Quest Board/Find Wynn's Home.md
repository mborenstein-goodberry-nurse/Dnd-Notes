---
type: Quest
subtype: Lore
priority: 2
questNum: 17
date: 04-15-2026
campaign: Sands of Desolation
world: Astodan
location: null
fc-calendar: Sands of Desolation
gameDate: Not set
pixel-banner-flag-color: blue
fc-category: Quests
status: Completed
reconstructionOriginalStatus: Completed
summary: Reached [[Ember's Rest]] in Session 67; reunited Wynn with Tessa and obtained aid, a map and a possible route into
  the city.
tags: []
questGiver: '[[Narci]]'
assigned: '[[We Go Under Mourn]]'
people:
- '[[Narci]]'
- '[[Wynn]]'
- '[[Caspian]]'
- '[[Tessa]]'
- '[[Chalar-Nali]]'
places:
- '[[Shadowfell (Astodan)]]'
- '[[City of Brass (Shadowfell)]]'
- '[[Ember''s Rest]]'
organizations: []
mysteries:
- '[[Wynn''s Curse and Exile]]'
party: Shadowfell
aliases: []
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
> > **Priority:** `INPUT[inlineSelect(option(1, Time-Critical), option(2, Important), option(3, Scheduled), option(4, Side Quest), option(5, Neutral)):priority]`
>
> > [!blank|brown]
> > **Quest Giver:** `=this.questGiver`
> >
> > **Assigned:** `=this.assigned`
> >
> > **Party:** `=this.party`
> >
> > **Quest #:** `=this.questNum`
> >
> > **Aliases:** `INPUT[inlineList:aliases]`

#### Overview

[[Narci]] identified [[Wynn]]’s former Shadar-Kai village as a possible source of assistance. The party initially chose Castle Ravenbrook, then followed the northern route proposed by [[Caspian]] to [[Ember's Rest]]. The village was devastated, but survivors supplied the party with a new mission and information about a route into the city.

#### Progression

- [x] Locate and reach Wynn’s former village
- [x] Determine whether the community can assist the party in entering the city

#### Developments

- **[[We Go Under Mourn]] (Session 63):** Wynn describes the village and suggests visiting; Caspian wins the contest deciding the castle route.
- **[[The Shadows Loom]] (Session 64):** Village remains an alternative if the castle cannot help.
- **[[Castlevania]] (Session 65):** The party discusses traveling north to the village or entering the city. Frail provides a possible city route; the village remains unvisited.


- **[[Waffles cries after a rock]] (Session 66):** The party chooses the village route and reaches sight of the encampment.
- **[[Rest in Embers]] (Session 67):** Reaches the ruined village; Wynn finds Tessa and Chalar-Nali offers assistance. The objective is fulfilled.

#### Rewards

Reunion with [[Tessa]]; [[Chalar-Nali]] offers weapons, [[Light Bomb|Light Bombs]], a map and information about a route into the city in connection with [[Destroy the Spires]]. Further assistance is conditional.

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
