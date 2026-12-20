---
type: Quest
subtype: Diplomacy
priority: 2
questNum: 20
date: 12-09-2026
campaign: Sands of Desolation
world: Astodan
fc-calendar: Sands of Desolation
gameDate: Not set
pixel-banner-flag-color: blue
fc-category: Quests
status: Completed
summary: "Imperial support pledged in S70 after Biara’s defeat and Queen Isabel’s rescue; near-castle hostile forces defeated in S71. Broader political restructuring unverified."
tags: []
questGiver: []
assigned: '[[All the Homies love Garth the Guild Guard]]'
people:
- '[[Garth]]'
- '[[Queen Isabel]]'
- '[[Biara]]'
- '[[Alaric]]'
- '[[Jimminey]]'
places:
- '[[Griffin Empire]]'
- '[[Crownsburrow]]'
- '[[Griffin Home]]'
- '[[Isabel''s Castle]]'
organizations:
- '[[Old Guard]]'
- '[[Red Church]]'
- '[[Red Templars]]'
- '[[Vindicators]]'
- '[[Grand Arbiters]]'
mysteries:
- '[[Queen Isabel''s Transformation]]'
party: Material Plane
aliases: []
---
### [[Unite the Griffin Empire]]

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

The Material Plane party sought allies against the undead. After exposing and defeating [[Biara]], the adventurers freed [[Queen Isabel]], secured her pledge of imperial support, and cleared remaining enemies near the castle. The primary alliance objective is fulfilled; the full restructuring of imperial institutions is not established.

#### Progression

- [x] Investigate the reported divisions
- [x] Obtain an audience and expose the impostor
- [x] Survive the confrontation
- [x] Establish a viable alliance against the undead

- [x] Restore Queen Isabel and clear remaining hostile forces near the castle

#### Developments


- **[[All the Homies love Garth the Guild Guard]]:** Objective established.

- **[[Hit the Ground Running]] (Session 68):** The party sees tensions between the guards, concealed Infernal markings and the Red Church’s influence. Biara’s disguise drops, and the Vindicators transform. No alliance is secured.
- **[[Omnomicon Question Session]] (Session 68.5):** The Omnomicon explains Alaric’s prior office and how the leadership change strengthened his faith’s influence; no new alliance is established.

- **[[What Goes Up, Must Come Down]] (Session 70):** Biara defeated and genuine queen freed; Isabel promises the full support of the Griffin Empire.
- **[[Telephone with Emily (Missed Session)]] (Session 71):** The remaining manticores and death knights near the castle are defeated. Emily’s supplemental May 12 account recalls that the kingdom was saved. Completed; detailed political arrangements remain unverified.
- **[[Old Friends, New Allies]] (Session 79):** Griffin Home is rebuilding; griffins and shops have returned and imperial forces and Old Guard largely contain residual resistance. The extent of the recovery and the status of individual factions remain unverified.

#### Rewards

Queen Isabel’s pledge of the full support of the [[Griffin Empire]]. No separate monetary reward established.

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

See [[Worlds/Astodan/History/Restoration of Queen Isabel|Restoration of Queen Isabel]] for the S58–79 political and historical sequence. The pledge and immediate liberation fulfill the alliance objective, not a complete restructuring of imperial institutions. [[Oppose the Undead in the Material Plane]] and the agreed regional objectives are separate ongoing missions.
