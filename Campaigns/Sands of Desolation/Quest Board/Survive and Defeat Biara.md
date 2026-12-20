---
type: Quest
subtype: Survival
priority: 1
questNum: 23
date: 05-01-2026
campaign: Sands of Desolation
world: Astodan
fc-calendar: Sands of Desolation
gameDate: Not set
pixel-banner-flag-color: blue
fc-category: Quests
status: Completed
reconstructionOriginalStatus: Completed
summary: Biara was defeated in Isabel’s Castle and her remaining corrupted paladins burned away in Session 70.
tags: []
questGiver: []
assigned: '[[Hit the Ground Running]]'
people:
- '[[Biara]]'
- '[[Queen Isabel]]'
- '[[Alaric]]'
- '[[Jimminey]]'
- '[[Veldrin]]'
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
aliases: []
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

The party exposed [[Biara]], a greater succubus impersonating [[Queen Isabel]], and survived the ensuing confrontation at [[Isabel's Castle]]. Veldrin defeated Biara; permanent destruction across all planes is not established.

#### Progression

- [x] Expose the impostor
- [x] Survive the confrontation
- [x] Defeat Biara

#### Developments

- **[[Hit the Ground Running]] (Session 68):** Biara’s disguise collapses after Jimminey casts Heat Metal. The party faces Biara and her transformed guards. No outcome or casualties established.

- **[[Corrupted Castle Calamity]] (Session 69):** The battle continues; no resolution yet.
- **[[What Goes Up, Must Come Down]] (Session 70):** Veldrin defeats Biara, her charm ends, the remaining corrupted paladins burn away, and initiative ends. Jimminey is banished following his infernal transformation. Quest Completed.

#### Rewards

The immediate threat is defeated, permitting [[Return Queen Isabel]] and progress toward [[Unite the Griffin Empire]]. No separate external reward established. Veldrin recovers the [[Campaigns/Sands of Desolation/Other/Broken-Heart Locket|Broken-Heart Locket]] from Biara's remains and gives it to Diane for later identification; this is a recorded recovered possession, not a promised quest reward.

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

Part of [[Worlds/Astodan/History/Restoration of Queen Isabel|Restoration of Queen Isabel]]. The genuine queen's rescue and imperial pledge are separate achievements. Biara's immediate defeat is established; permanent destruction across all planes is not.
