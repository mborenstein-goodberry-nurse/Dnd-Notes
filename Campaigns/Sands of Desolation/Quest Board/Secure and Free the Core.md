---
type: Quest
subtype: Lore
priority: 2
questNum: 7
date: 11-27-2026
campaign: Sands of Desolation
world: Astodan
fc-calendar: Sands of Desolation
gameDate: Not set
pixel-banner-flag-color: blue
fc-category: Quests
status: Completed
summary: Reach, secure and free the Infinite Mausoleum’s core as directed by the Curator.
tags: []
questGiver: '[[Worlds/Astodan/People/The Curator|The Curator]]'
assigned: '[[Campaigns/Sands of Desolation/Session Journal/A Rest Before Battle|A Rest Before Battle]]'
people:
- '[[Worlds/Astodan/People/The Curator|The Curator]]'
places:
- '[[Worlds/Astodan/Places/Infinite Mausoleum|Infinite Mausoleum]]'
organizations: []
mysteries:
- '[[Campaigns/Sands of Desolation/Mysteries/The Curator’s Corruption|The Curator’s Corruption]]'
aliases: []
---
### Secure and Free the Core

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
> > **Quest #:** `=this.questNum`
> >
> > **Aliases:** `INPUT[inlineList:aliases]`

#### Overview

The Curator instructs the party to secure and free the core. Completing rooms shortens the distance to it.

#### Progression

- [x] Receive the instructions ([[Campaigns/Sands of Desolation/Session Journal/A Rest Before Battle|A Rest Before Battle]]).
- [x] Reach the ruined elven city and the golden doors.
- [x] Secure and free the core ([[Campaigns/Sands of Desolation/Session Journal/The Mausoleum’s Final Test|The Mausoleum’s Final Test]]).

#### Developments

- **[[Campaigns/Sands of Desolation/Session Journal/A Rest Before Battle|A Rest Before Battle]]:** Mirage reduces the Curator’s apparent corruption with Mending. He reboots; the core objective remains unfinished.

- **[[Campaigns/Sands of Desolation/Session Journal/The Mausoleum’s Final Test|The Mausoleum’s Final Test]]:** The party defeated a monster to free the core and passed the Curator’s test.

#### Rewards

Items intended to defeat aberrations; individual items and recipients remain unknown.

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

> [!info]- Reconstruction provenance (OOC)
> The May 30 handwritten notes establish the assignment and the reboot, not completion. The retrospective description and Wiley’s clarification establish completion in the probable Session 33, when the party defeated a monster to free the core.
