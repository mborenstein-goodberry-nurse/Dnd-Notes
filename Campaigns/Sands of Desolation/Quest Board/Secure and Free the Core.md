---
type: Quest
subtype: Other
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
summary: "The party defeated a monster, freed the Infinite Mausoleum’s core and passed the Curator’s staged test in Session 33. The award was items intended to defeat aberrations; identities unrecorded."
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
> > **Mission Type:** `INPUT[inlineSelect(option(Crafting), option(Delivery), option(Diplomacy), option(Errand/Shopping), option(Fetch), option(Infiltration), option(Investigation), option(Lore), option(Neutralization), option(Rescue), option(Restoration), option(Survival), option(Other)):subtype]`
> >
> > **Priority:** `INPUT[inlineSelect(option(1, Time-Critical), option(2, Important), option(3, Scheduled), option(4, Side Quest), option(5, Neutral)):priority]`
>
> > [!blank|brown]
> > **Quest Giver:** `=choice(none(this.questGiver), "—", this.questGiver)`
> >
> > **Assigned:** `=this.assigned`
> >
> > **Quest #:** `=this.questNum`
> >
> > **Aliases:** `INPUT[inlineList:aliases]`

#### Overview

[[The Curator]] instructed the party to secure and free the [[Infinite Mausoleum]]'s core. Completing rooms shortened the distance to it. The party defeated a monster to free the core in S33 and passed the Curator's test. His apparent corruption was staged, not genuine.

#### Progression

- [x] Receive the instructions ([[Campaigns/Sands of Desolation/Session Journal/A Rest Before Battle|A Rest Before Battle]]).
- [x] Reach the ruined elven city and the golden doors.
- [x] Secure and free the core ([[Campaigns/Sands of Desolation/Session Journal/The Mausoleum’s Final Test|The Mausoleum’s Final Test]]).

#### Developments

- **[[Campaigns/Sands of Desolation/Session Journal/A Rest Before Battle|A Rest Before Battle]]:** In S32, Mirage uses Mending on what appears to be the Curator's corruption. He reboots; the core objective remains unfinished at that checkpoint.

- **[[Campaigns/Sands of Desolation/Session Journal/The Mausoleum’s Final Test|The Mausoleum’s Final Test]]:** In S33, the party defeats a monster to free the core and passes the Curator’s test. The apparent corruption is revealed as staged; the party was being trained to confront an undisclosed enemy. The creature's identity and precise combat details are not preserved. The wider network and Greater Good remain separate unanswered questions.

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
> The May 30 handwritten notes establish the assignment and the reboot, not completion. The retrospective description and Wiley’s clarification establish completion in canonical Session 33, when the party defeated a monster to free the core.
