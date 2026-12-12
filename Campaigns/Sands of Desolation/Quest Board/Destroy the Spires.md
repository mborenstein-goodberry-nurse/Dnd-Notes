---
type: Quest
subtype: Other
priority: 2
questNum: 19
date: 04-09-2026
campaign: Sands of Desolation
world: Astodan
location: null
fc-calendar: Sands of Desolation
fc-date:
  year: 0
  month: 0
  day: 0
pixel-banner-flag-color: blue
fc-category: Quests
status: Active
reconstructionOriginalStatus: Active
summary: One of three Shadowfell beacons destroyed; the northern spire is next. Disable at least two using paired Light Bombs to disrupt convergence.
tags: []
questGiver: '[[Chalar-Nali]]'
assigned: '[[Rest in Embers]]'
people:
- '[[Chalar-Nali]]'
- '[[Thornwick]]'
- '[[Damien Castellanos]]'
- '[[Jonks]]'
- '[[Waffles]]'
places:
- '[[Ember''s Rest]]'
- '[[Shadowfell (Astodan)]]'
- '[[City of Brass (Shadowfell)]]'
organizations:
- '[[Shadar-Kai]]'
mysteries:
- '[[The Necrotic Spires]]'
- '[[The Fox''s Rise to Power]]'
party: Shadowfell
---
### [[Destroy the Spires]]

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

[[Chalar-Nali]] reports that three great beacons are converging the planes around the [[City of Brass (Shadowfell)|City of Brass]]. Disabling at least two gives a fighting chance of keeping the planes separate. The group accepts her request and receives a map, weapons and six [[Light Bomb|Light Bombs]]. This is a concrete supporting mission for [[Sever the Planar Connection]], not proof that disabling the beacons alone ends the merger.

#### Progression

- [x] Obtain the means to disable the beacons (six Light Bombs)
- [x] Obtain a map and directions
- [x] Reach the first beacon
- [x] Disable the first beacon
- [ ] Reach and disable the second beacon
- [ ] Assess the effect on convergence; consider the third if necessary

#### Developments

- **[[Rest in Embers]] (Session 67):** The party accepts the mission, receives the map and distributes three devices each to [[Thornwick]] and [[Damien Castellanos|Damien]]. The group sets out toward the nearest visible spire; no beacon has yet been disabled.

- **[[Campaigns/Sands of Desolation/Session Journal/Here comes Trouble, and make it Double|Here comes Trouble, and make it Double]] (Session 72):** The party approaches the first spire and observes two Nightwalker guardians.
- **[[Campaigns/Sands of Desolation/Session Journal/Back from the Break!|Back from the Break!]] (Session 75):** Damien and Thornwick activate two Light Bombs together. The first spire is destroyed; four bombs remain, assuming no further losses. Waffles and Thornwick regain partial mobility.
- **[[Campaigns/Sands of Desolation/Session Journal/Session 80|Session 76]] (Session 76):** The party selects the northern spire and ends approximately half a day away. The group reiterates that disabling two spires is required to obtain a secret castle route.

#### Rewards

Potential assistance from the surviving [[Shadar-Kai]], information about an entry route to the city, and a chance to interfere with convergence. No guarantee of success or of reaching Thornwick’s son.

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

See [[Light Bomb]] for recorded magical properties, simultaneous paired use, and the warning concerning active Fox taint. Each spire is reportedly guarded by one or two [[Nightwalker|Nightwalkers]]. The party has destroyed one spire and selected the northern target. The original one-minute countdown recorded in Session 67 was explicitly revised at the table to **three rounds** in Session 75. The earlier instruction remains historical evidence.

