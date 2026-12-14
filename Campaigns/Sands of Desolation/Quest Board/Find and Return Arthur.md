---
type: Quest
subtype: Other
priority: 4
questNum: 29
date: 12-13-2026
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
summary: Diane promises Stan Callahan-Morgan to do everything in her power to find Arthur and bring him home if he survives; Weary signs the magical
  agreement as collateral.
tags: []
questGiver: '[[Stan Callahan-Morgan]]'
assigned: '[[Campaigns/Sands of Desolation/Session Journal/All''s Well That Ends Well|All''s Well That Ends Well]]'
people:
- '[[Arthur Morgan]]'
- '[[Diane]]'
- '[[Weary]]'
- '[[Sprout]]'
places:
- '[[Arthur''s Family Farm]]'
- '[[Sparrow]]'
organizations: []
mysteries:
- '[[The Separation of Arthur, Damien and Soren]]'
party: Material Plane
---
### [[Find and Return Arthur]]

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

At Arthur's family farm, [[Diane]] and [[Weary]] tell [[Stan Callahan-Morgan]] about the events at Helm. [[Sprout]]'s continued existence raises doubts about Arthur's apparent death. Diane promises to do everything in her power to find Arthur and bring him home if he survives. Stan requests a written contract; Diane signs and Weary signs as collateral. The agreement is magical, but its penalties and binding mechanics are not established. The party's knowledge of Arthur's survival and whereabouts remains incomplete.

#### Progression

- [x] Make the agreement with Stan
- [ ] Establish whether Arthur survives in a form that can be returned
- [ ] Find Arthur and bring him home if possible

#### Developments

- **[[Campaigns/Sands of Desolation/Session Journal/All's Well That Ends Well|All's Well That Ends Well]] (Session 80):** Contract accepted by Diane and Weary. The radiant octopus at the well raises questions about Arthur; its identity is confirmed in player reconstruction, but the characters' knowledge and the manifestation's nature remain uncertain.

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
