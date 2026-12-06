---
type: Quest
subtype: Investigation
priority: 5
questNum: 8
date: 12-06-2026
campaign: Bullets and Broncos
world: Ithredell
fc-calendar: Bullets and Broncos
pixel-banner-flag-color: blue
fc-category: Quests
status: Unknown
summary: Investigate mysterious crying in the hills, peculiar magic-using goblins near Prickle Patch, and disappearances
  south of Baker’s Field.
tags: null
gameDate: Not set
banner: z_Assets/Bullets and Broncos/Bullets and Broncos.png
banner-height: 380
content-start-position: 380
questGiver: null
assigned: null
people:
- '[[Worlds/Ithredell/People/Fredericho Mombazzge|Fredericho Mombazzge]]'
- '[[Worlds/Ithredell/People/Miss Sweetwater|Miss Sweetwater]]'
places:
- '[[Worlds/Ithredell/Places/Prickle Patch|Prickle Patch]]'
- '[[Worlds/Ithredell/Places/Baker''s Field|Baker''s Field]]'
organizations: []
mysteries: []
---

### [[Creature Club Investigations]]

> [!fas-infobox|right no-title] Quest Overview
> ## ✧ Quest Overview ✧
>
> *`=this.summary`*
>
> > [!blank]
> > **Status:** `=this.status`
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

Investigate mysterious crying in the hills, peculiar magic-using goblins near [[Worlds/Ithredell/Places/Prickle Patch|Prickle Patch]], and disappearances south of [[Worlds/Ithredell/Places/Baker's Field|Baker’s Field]].

#### Progression

- Three offers recorded in Session 16; outcomes not established.

#### Developments

Three offers recorded in Session 16; outcomes not established.

#### Rewards

Crying: 100 gp sapphire. Disappearances: Iron Bands of Bilarro. Goblins: no stated reward.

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
> Valerie First 25 Sessions.zip (original Valerie journal) Session 16
