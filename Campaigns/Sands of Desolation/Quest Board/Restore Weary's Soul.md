---
type: Quest
subtype: Fetch
priority: 2
questNum: 31
date: 12-20-2026
campaign: Sands of Desolation
world: Astodan
fc-calendar: Sands of Desolation
gameDate: Not set
pixel-banner-flag-color: blue
fc-category: Quests
status: Completed
summary: The missing portion of Weary's soul was returned in Session 23 after the exchange involving Hero’s Bane; S24 confirms his whole soul was restored.
tags: []
questGiver: []
assigned: null
people:
- '[[Campaigns/Sands of Desolation/The Party/Weary|Weary]]'
- '[[Worlds/Astodan/People/Havoc|Havoc]]'
- '[[Campaigns/Sands of Desolation/The Party/Grayson|Grayson]]'
places:
- '[[Luciferian Caldera]]'
organizations: []
mysteries: []
aliases: []
---
### [[Restore Weary's Soul]]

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

Weary sought to regain the portion of his soul consumed by [[Worlds/Astodan/People/Havoc|Havoc]] through [[Campaigns/Sands of Desolation/Other/Havoc's Sword|Hero's Bane]]. His missing fragment was restored in Session 23. The subsequent recap confirmed his whole soul was restored, although some red coloration remained.

#### Progression

- [x] Locate Havoc's sword
- [x] Establish the possibility of recovering the missing soul fragment
- [x] Recover the missing portion of Weary's soul

#### Developments

- **[[A Mound of Flesh]] (Session 21):** The sword is recovered from the mound. Weary handles it and experiences a connection to the missing portion of his soul. No restoration has yet occurred.
- **[[Away to the Caldera!]] (Session 22):** Weary learns privately that recovery of his missing fragment is possible. No completed recovery in this encounter.
- **[[Free of the Sword]] (Session 23):** Grayson takes Hero's Bane and disappears during an exchange; Havoc manifests before the party and Weary recovers his missing fragment. The full mechanics and terms of the exchange are not established.
- **[[A Soul of Light]] (Session 24):** The recap confirms Weary possesses his whole soul again, though some earlier red markings remain.

**Checkpoint status:** Completed in Session 23. Later soul-related injuries and conditions are separate developments, not a reopening of this objective.

#### Rewards

Restoration of the missing soul fragment; no independent external reward established.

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
> Owner-approved retrospective quest, registered December 20, 2026 (Q031). No formal quest giver, assigned session, or current split-party responsibility is inferred. The S21 bargain to free Havoc in return for the fragment and protection is tentative player recollection; S22 privately shows the one-fifth fragment and proposed conditions, not an accepted exchange. Never attribute the private conditions to the whole party. S23 original journal and S24 recorded recap corroborate restoration; the complete terms and Grayson's circumstances during the exchange remain unverified. See [[Campaigns/Sands of Desolation/The Party/Weary|Weary]] for later, distinct soul conditions.
