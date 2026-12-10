---
type: Quest
subtype: Other
priority: 2
questNum: 50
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
summary: Rally the Griffin Empire against the undead threat; Biara has been exposed as the impostor and the audience has turned
  hostile.
tags: []
questGiver: []
assigned: '[[All the Homies love Garth the Guild Guard]]'
people:
- '[[Garth]]'
- '[[Queen Isabel]]'
- '[[Biara]]'
- '[[Alaric]]'
- '[[Jimminey]]'
places:
- '[[Griffin Empire]]'
- '[[Crownsburrow]]'
- '[[Griffin Home]]'
- '[[Isabel''s Castle]]'
organizations:
- '[[Old Guard]]'
- '[[Red Church]]'
- '[[Red Templars]]'
- '[[Vindicators]]'
- '[[Grand Arbiters]]'
mysteries:
- '[[Queen Isabel''s Transformation]]'
party: Material Plane
---
### [[Unite the Griffin Empire]]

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

The Material Plane party seeks allies against the undead. Garth warned of political division; the party travels through the empire and obtains an audience. [[Biara]] is exposed as a greater succubus impersonating [[Queen Isabel]]. [[Survive and Defeat Biara]] is the immediate objective; a stable alliance remains unachieved.

#### Progression

- [x] Investigate the reported divisions
- [x] Obtain an audience and expose the impostor
- [ ] Survive the confrontation
- [ ] Establish a viable alliance against the undead

#### Developments


- **[[All the Homies love Garth the Guild Guard]]:** Objective established.

- **[[Hit the Ground Running]] (Session 68):** The party sees tensions between the guards, concealed Infernal markings and the Red Church’s influence. Biara’s disguise drops, and the Vindicators transform. No alliance is secured.
- **[[Omnomicon Question Session]] (Session 68.5):** The Omnomicon explains Alaric’s prior office and how the leadership change strengthened his faith’s influence; no new alliance is established.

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
