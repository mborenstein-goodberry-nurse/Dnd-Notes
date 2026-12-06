---
type: Quest
subtype: Other
priority: 5
questNum: 6
date: 12-06-2026
campaign: Bullets and Broncos
world: Ithredell
fc-calendar: Bullets and Broncos
pixel-banner-flag-color: blue
fc-category: Quests
status: Completed
summary: Resolve the bounty on Raggedy Anne and her Stuffed Soldiers.
tags: null
gameDate: Not set
banner: z_Assets/Bullets and Broncos/Bullets and Broncos.png
banner-height: 380
content-start-position: 380
questGiver: null
assigned: null
people:
- '[[Worlds/Ithredell/People/Raggedy Anne|Raggedy Anne]]'
- '[[Worlds/Ithredell/People/Raggedy Andy|Raggedy Andy]]'
places:
- '[[Worlds/Ithredell/Places/Splinterwood|Splinterwood]]'
organizations: []
mysteries: []
---

### [[Raggedy Anne Bounty]]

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
> > **Quest #:** `=this.questNum`

#### Overview

Resolve the bounty on [[Worlds/Ithredell/People/Raggedy Anne|Raggedy Anne]] and her Stuffed Soldiers.

#### Progression

- [x] Party helped Andy with his illness; Anne moved to [[Worlds/Ithredell/Places/Splinterwood|Splinterwood]] in Session 19.

#### Developments

Party helped Andy with his illness; Anne moved to [[Worlds/Ithredell/Places/Splinterwood|Splinterwood]] in Session 19.

#### Rewards

400 gp listed on wanted poster; actual payment not confirmed.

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

> [!note]- OOC — Source and reconstruction scope
> Valerie First 25 Sessions.zip (original Valerie journal) wanted posters and Session 19; Player clarification, 2026-12-05
