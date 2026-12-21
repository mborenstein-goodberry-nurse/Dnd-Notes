---
type: Quest
subtype: Neutralization
priority: 1
questNum: 14
date: 12-09-2026
campaign: Sands of Desolation
world: Astodan
fc-calendar: Sands of Desolation
gameDate: Not set
pixel-banner-flag-color: blue
fc-category: Quests
status: Active
summary: Stop the merger of the Shadowfell and Material Plane. Two of three beacons have been destroyed; the supporting mission is complete, but severance is not established.
tags: []
questGiver: '[[Narci]]'
assigned: '[[The Gay Clicker]]'
people:
- '[[Narci]]'
- '[[Wynn]]'
- '[[Caspian]]'
- '[[Frail Grim]]'
- '[[The Fox]]'
- '[[Chalar-Nali]]'
- '[[Frell]]'
- '[[Slick]]'
places:
- '[[Shadowfell (Astodan)]]'
- '[[City of Brass (Shadowfell)]]'
- '[[Castle Ravenbrook]]'
- '[[Ember''s Rest]]'
organizations: []
mysteries:
- '[[The Necrotic Spires]]'
- '[[The Fox''s Rise to Power]]'
party: Shadowfell
aliases: []
---
### [[Sever the Planar Connection]]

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

[[Narci]] directs the expedition to infiltrate [[The Fox]]’s refuge and stop the merger. Frail offers a sewer route; Chalar-Nali subsequently identifies three beacons and proposes disabling at least two. [[Destroy the Spires]] tracks that supporting mission. The overall connection is not yet severed.

#### Progression

- [x] Enter the Shadowfell
- [x] Identify the city associated with the Fox’s refuge
- [ ] Locate the precise refuge and establish access, if that route is pursued
- [x] Find a possible route into the city
- [x] Obtain a proposed means of disrupting the convergence
- [x] Carry out [[Destroy the Spires]]
- [ ] Determine whether the planar connection persists
- [ ] Sever the connection

#### Developments

- **[[The Gay Clicker]] (Session 57):** Objective established.
- **[[We Go Under Mourn]] (Session 63):** Narci gives the infiltration briefing; the party enters the plane, observes corresponding spires, and loses the original return portal after the forest fire.
- **[[Castlevania]] (Session 65):** Frail Grim offers a route into the City of Brass via the sewers, undercity and upper city (route recovered from the Session 66 recap). No severance has occurred.


- **[[Rest in Embers]] (Session 67):** Chalar-Nali describes the three beacons and supplies a plan. The expedition departs toward them; no effect on the connection has yet been observed.

- **[[Campaigns/Sands of Desolation/Session Journal/Back from the Break!|Back from the Break!]] (Session 75):** The first spire falls. Two victims of the Fox regain partial mobility, but no global change in convergence is established. The Fox claims an unnamed lich above the Shadowfell directs the merger.
- **[[Campaigns/Sands of Desolation/Session Journal/Skull and Bones|Skull and Bones]] (Session 76):** The party travels toward the northern spire; the supporting mission is still active.

- **[[Campaigns/Sands of Desolation/Session Journal/A Change of Feathers|A Change of Feathers]]–[[Campaigns/Sands of Desolation/Session Journal/Quicky Licky Thornwicky|Quicky Licky Thornwicky]] (Sessions 77–78):** Frell and Slick offer help and a secret entry route. The northern beacon falls, fulfilling [[Destroy the Spires]]. No global change in convergence is established. The route has not yet been disclosed.
- **Supplemental clarification (December 13, 2026):** The third beacon remains and two Light Bombs are available. Destroying the remaining beacon or attempting to destroy the Fox’s lair are possible courses of action, not committed plans or proven means of severance.

**S90 checkpoint:** The city and potential access routes are identified, not the precise refuge or confirmed entry. [[Destroy the Spires]] is Completed at its established two-beacon minimum. The third stands; two Light Bombs remain. No choice between the potential next courses of action or demonstrable severance of the connection is established. The original return portal is not a substitute for determining whether the planes remain connected.

> [!warning]- Session 91 supplemental evidence (OOC)
> Wiley describes natural planar focal points at Luciferian Caldera and the Tower of Icarus, a minor infernal merge at the former Demon Royale and a mortal/portal requirement in the ritual enabling the spires. These are context, not evidence the Shadowfell connection is severed, that all breaches work the same way, or that another beacon was destroyed.
>
> *Source: [[Reconstruction/Sands of Desolation/Live Session Records/Session 91 - Reconstruction Record|Session 91 reconstruction record]].*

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
