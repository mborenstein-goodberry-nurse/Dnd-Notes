---
type: Quest
subtype: Investigation
priority: 2
questNum: 18
date: 04-15-2026
campaign: Sands of Desolation
world: Astodan
fc-calendar: Sands of Desolation
gameDate: Not set
pixel-banner-flag-color: blue
fc-category: Quests
status: Completed
reconstructionOriginalStatus: Completed
summary: Reached Castle Ravenbrook and obtained Frail Grim’s suggested route into the Shadowfell City of Brass in Session 65.
tags: []
questGiver: '[[Narci]]'
assigned: '[[We Go Under Mourn]]'
people:
- '[[Narci]]'
- '[[Caspian]]'
- '[[Frail Grim]]'
- '[[Bernard]]'
places:
- '[[Shadowfell (Astodan)]]'
- '[[City of Brass (Shadowfell)]]'
- '[[Castle Ravenbrook]]'
organizations: []
mysteries:
- '[[The Raven Queen''s Imprisonment]]'
party: Shadowfell
aliases: []
---
### [[Find the Castle Ravenbrook]]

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

Find Castle Ravenbrook, one of Narci’s suggested sources of help, and determine whether its occupant can provide a way into the City of Brass.


#### Progression

- [x] Find [[Castle Ravenbrook]]
- [x] Determine whether there is a way into the [[City of Brass (Shadowfell)|City of Brass]]


#### Developments

- **[[We Go Under Mourn]] (Session 63):** Narci suggests the castle; the party chooses it as their first destination.
- **[[The Shadows Loom]] (Session 64):** Caspian guides the party toward the castle via Grobnak Peak.
- **[[Castlevania]] (Session 65):** The party reaches the castle, meets Frail Grim and receives a suggested route via the sewers, undercity and upper city (as clarified by A28 in the [[Waffles cries after a rock|Session 66]] opening recap). The original objective is complete; actually entering the city is a separate step in [[Sever the Planar Connection]].


#### Rewards

A possible route into the Shadowfell City of Brass; no guaranteed safe passage or external reward established.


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
