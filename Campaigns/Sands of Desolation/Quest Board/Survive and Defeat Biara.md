---
type: Quest
subtype: Survival
priority: 1
questNum: 53
date: 05-01-2026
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
reconstructionOriginalStatus: Completed
summary: Survive the confrontation at Isabel’s Castle and defeat Biara, the greater succubus exposed as Queen Isabel’s impostor.
tags: []
questGiver: []
assigned: '[[Hit the Ground Running]]'
people:
- '[[Biara]]'
- '[[Queen Isabel]]'
- '[[Alaric]]'
- '[[Jimminey]]'
places:
- '[[Isabel''s Castle]]'
- '[[Griffin Home]]'
organizations:
- '[[Vindicators]]'
- '[[Red Church]]'
mysteries:
- '[[Queen Isabel''s Transformation]]'
- '[[Jimminey''s Infernal Contract]]'
party: Material Plane
---
### [[Survive and Defeat Biara]]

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

The party exposes [[Biara]] in [[Isabel's Castle]]. Eight [[Vindicators]] transform into half-devil hybrids and two [[Erinyes]] descend. The session ends before combat resolution; survival and defeating the revealed threat are the immediate objectives.

#### Progression

- [x] Expose the impostor
- [ ] Survive the confrontation
- [ ] Defeat Biara

#### Developments

- **[[Hit the Ground Running]] (Session 68):** Biara’s disguise collapses after Jimminey casts Heat Metal. The party faces Biara and her transformed guards. No outcome or casualties established.

#### Rewards

Remove the immediate threat posed by Biara; potential progress toward [[Unite the Griffin Empire]]. No reward or restoration of Queen Isabel established.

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
