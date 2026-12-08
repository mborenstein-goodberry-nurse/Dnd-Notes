---
type: Quest
subtype: Other
priority: 4
questNum: 12
date: 12-08-2026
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
summary: Find Weary’s missing parents, Ernon and Divari Quest.
tags: []
questGiver: []
assigned: null
people:
- '[[Campaigns/Sands of Desolation/The Party/Weary|Weary]]'
- '[[Campaigns/Sands of Desolation/The Party/Diane|Diane]]'
- '[[Worlds/Astodan/People/Ernon Quest|Ernon Quest]]'
- '[[Worlds/Astodan/People/Divari Quest|Divari Quest]]'
places:
- '[[Worlds/Astodan/Places/Tangambalanga|Tangambalanga]]'
organizations: []
mysteries:
- '[[Campaigns/Sands of Desolation/Mysteries/The Disappearance of Weary''s Family|The
  Disappearance of Weary''s Family]]'
---

### [[Find Weary's Family]]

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

Weary continues to seek his missing parents as a personal objective. The mystery tracks what happened to them; this quest tracks finding them, not a guarantee that they are alive or can be rescued.

#### Progression

- [x] Investigate the family home after correspondence stopped
- [ ] Establish their whereabouts
- [ ] Reach their location and find them (or recover their remains, if deceased)

#### Developments

- **Pre-campaign / Session 0:** Weary and Diane search unsuccessfully after the letters stop.
- **[[Campaigns/Sands of Desolation/Session Journal/Travel & Lore for Weary|Travel & Lore for Weary]]:** Weary and Warrick discuss the disappearance without establishing their fate.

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

> [!info]- Reconstruction provenance (OOC)
> Self-directed objective confirmed or approved by the player on December 8, 2026, at the Session 52 reconstruction checkpoint. Exact formal assignment not recorded; no NPC quest giver or assignment date inferred. Quest number reflects registration in the reconstructed board, not the original date of discovery.
