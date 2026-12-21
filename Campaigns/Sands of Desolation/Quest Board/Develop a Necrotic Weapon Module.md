---
type: Quest
subtype: Crafting
priority: 4
questNum: 30
date: 12-14-2026
campaign: Sands of Desolation
world: Astodan
fc-calendar: Sands of Desolation
gameDate: Not set
pixel-banner-flag-color: blue
fc-category: Quests
status: Active
summary: Qhira seeks to infuse necrotic regenerative energy into her weapon. The hammer and scroll have been recovered; successful
  fabrication remains unverified.
tags: []
questGiver: []
assigned: '[[Krack a Lackin]]'
people:
- '[[Qhira]]'
- '[[Grayson]]'
- '[[Weary]]'
- '[[Everyone]]'
places:
- '[[Hallowed Bastion]]'
organizations: []
mysteries:
- '[[The Regenerative Material of the Necropolis]]'
party: Material Plane
aliases: []
---
### [[Develop a Necrotic Weapon Module]]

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

Qhira seeks materials for a year-long experiment, then investigates regenerative masonry and resolves to learn how to infuse its energy into her weapon. The weapon module is a specific practical goal, not proof that the broader experiment is complete. The practical objective is distinct from understanding the full ritual and properties of the material.

#### Progression

- [x] Investigate the regenerative stone and its forge
- [x] Recover the [[Necrotic Infusion Hammer]] and [[Necrotic Infusion Scroll]]
- [ ] Establish usable requirements for weapon infusion
- [ ] Fabricate the necrotic module and verify its properties

#### Developments

- **[[Old Friends, New Allies]] (Session 79):** Qhira joins the expedition seeking material from the Necropolis for a year-long experiment.
- **[[Penny in the Air...]] (Session 81):** Diane discusses defeating Xerac to permit Qhira’s retrieval of the steel she seeks.
- **Sessions 85–89:** The group explores the regenerative material and its forge; the complete requirements for fabrication remain unverified.
- **[[Krack a Lackin]] (Session 89):** Qhira obtains both tools and proposes creating a necrotic module during the long rest. The forge activation destroys the samples and erases portions of the scroll. The recovered scroll was initially full at 15 charges and regains 1d12 charges at dawn; the hammer acts as its conduit. The complete ritual, expenditure and remaining usable text are not established. Successful creation and the module’s properties are not confirmed.

- **[[Experimental Gloryholes]] (Session 90):** Grayson infuses his own flintlock with stored necrotic energy. This is a distinct achievement; no completed Qhira module is established. Keep the practical objective Active.
- **December 21, 2026 — player clarification (OOC):** Ben and Wiley have not yet settled whether Qhira completed the proposed module or the full hammer/scroll/module mechanics; she has not used it. The [[Campaigns/Sands of Desolation/Other/Gunblade Artificer|Gunblade Artificer]] allows custom modules agreed with the DM, but this particular module is not established as fabricated, installed, or usable. [[Reconstruction/Sands of Desolation/Production Supplemental Updates/2026-12-21 - Production Supplemental Update|December 21 Production supplemental update]].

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
