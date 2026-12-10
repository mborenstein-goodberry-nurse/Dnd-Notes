---
type: Quest
subtype: Other
priority: 1
questNum: 14
date: 12-09-2026
campaign: Sands of Desolation
world: Astodan
fc-calendar: Sands of Desolation
fc-date:
  year: 0
  month: 0
  day: 0
pixel-banner-flag-color: blue
fc-category: Quests
status: Active
summary: Infiltrate the Fox’s refuge in the Shadowfell City of Brass and sever the connection to the Material Plane; a possible entry route has been found.
tags: []
questGiver: '[[Narci]]'
assigned: '[[The Gay Clicker]]'
people:
- '[[Narci]]'
- '[[Wynn]]'
- '[[Caspian]]'
- '[[Frail Grim]]'
- '[[The Fox]]'
places:
- '[[Shadowfell (Astodan)]]'
- '[[City of Brass (Shadowfell)]]'
- '[[Castle Ravenbrook]]'
organizations: []
mysteries:
- '[[The Necrotic Spires]]'
- '[[The Fox''s Rise to Power]]'
party: Shadowfell
---
### [[Sever the Planar Connection]]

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

Narci directs the Shadowfell party to infiltrate the Fox’s refuge in the City of Brass and stop the merger. The precise mechanism for severing the connection remains unknown. Castle Ravenbrook has supplied a possible entry route.


#### Progression

- [x] Enter the Shadowfell
- [x] Identify the Fox’s refuge
- [x] Find a possible route into the city
- [ ] Infiltrate the city and reach the refuge
- [ ] Determine how to sever the connection
- [ ] Sever the connection


#### Developments

- **[[The Gay Clicker]] (Session 57):** Objective established.
- **[[We Go Under Mourn]] (Session 63):** Narci gives the infiltration briefing; the party enters the plane, observes corresponding spires, and loses the original return portal after the forest fire.
- **[[Castlevania]] (Session 65):** Frail Grim offers a route into the City of Brass via the sewers, undercity and upper city (route recovered from the Session 66 recap). No severance has occurred.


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
