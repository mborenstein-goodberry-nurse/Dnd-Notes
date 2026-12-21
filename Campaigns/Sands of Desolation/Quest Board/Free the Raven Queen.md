---
type: Quest
subtype: Rescue
priority: 4
questNum: 22
date: 12-10-2026
campaign: Sands of Desolation
world: Astodan
fc-calendar: Sands of Desolation
pixel-banner-flag-color: blue
fc-category: Quests
status: Active
summary: Jonks seeks to assist Frail Grim in securing the Raven Queen’s release; his renewed devotion and raven transformation are established, but her location and binding remain unknown.
tags: []
questGiver: '[[Frail Grim]]'
assigned: '[[Castlevania]]'
people:
- '[[Frail Grim]]'
- '[[Raven Queen]]'
- '[[Jonks]]'
- '[[Jonks Jr]]'
- '[[The Fox]]'
- '[[Chalar-Nali]]'
- '[[Frell]]'
places:
- '[[Shadowfell (Astodan)]]'
- '[[Castle Ravenbrook]]'
- '[[Ember''s Rest]]'
organizations: []
mysteries:
- '[[The Raven Queen''s Imprisonment]]'
- '[[The Fox''s Rise to Power]]'
party: Shadowfell
gameDate: Not set
aliases: []
---
### [[Free the Raven Queen]]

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

Frail Grim seeks allies to break the Raven Queen’s chains and marks Jonks to ensure commitment to restoration. Jonks accepts willingly; Jonks Jr. is also marked. Ozzy refuses the mark. Record the objective as Jonks’s demonstrated commitment within the Shadowfell party, not proof that everyone accepted it.


#### Progression

- [x] Learn that Frail Grim seeks the Queen’s release
- [x] Jonks accepts Frail’s mark
- [ ] Locate the Raven Queen
- [ ] Determine how to break the binding
- [ ] Free the Raven Queen


#### Developments

- **[[Castlevania]] (Session 65):** Frail reports the Queen is magically bound in a cage made by the Fox. Jonks voluntarily receives a permanent mark, and Jonks Jr. receives one as well. Their effects remain unknown.


- **[[Rest in Embers]] (Session 67):** [[Chalar-Nali]] reports that the Queen is still imprisoned within the Shadowfell. She does not identify the location or a means of breaking the binding.

- **[[Campaigns/Sands of Desolation/Session Journal/A Change of Feathers|A Change of Feathers]] (Session 77):** Frell marks Jonks, whose fox-like features disappear and are replaced by raven-like ones. The [[Quicky Licky Thornwicky|Session 78]] recap confirms his devotion to the Raven Queen. Her actual release or a method of breaking her binding is not established.

**S90 checkpoint:** The reports of imprisonment and offers of assistance are leads, not established access to the Queen. Neither mark’s precise power nor a reliable location or release method is known. Jonks and Jonks Jr.’s voluntary involvement and Ozzy’s refusal remain distinct; the quest is Active.

#### Rewards

No explicit reward promised. Frail offers help entering the City of Brass; the terms of the marks remain unknown.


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
