---
type: Quest
subtype: Investigation
priority: 4
questNum: 12
date: 12-08-2026
campaign: Sands of Desolation
world: Astodan
fc-calendar: Sands of Desolation
pixel-banner-flag-color: blue
fc-category: Quests
status: Completed
summary: "Completed in Session 60 when Ernon and Divari Quest were located alive. Freed in S62 under Reclaim Weary’s Keep; reunited with Weary in S68."
tags: []
questGiver: []
assigned: null
people:
- '[[Weary]]'
- '[[Diane]]'
- '[[Ernon Quest]]'
- '[[Divari Quest]]'
places:
- '[[Tangambalanga]]'
- '[[Weary''s Keep]]'
organizations: []
mysteries:
- '[[The Disappearance of Weary''s Family]]'
party: Material Plane
gameDate: Not set
aliases: []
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

Weary sought his missing parents as a personal objective. The objective was fulfilled when both were located alive beneath the keep in Session 60. Their rescue and the reclamation of the keep are tracked in [[Reclaim Weary's Keep]]. The explanation for their disappearance is tracked in [[The Disappearance of Weary's Family]].

#### Progression

- [x] Investigate the family home after correspondence stopped
- [x] Establish their whereabouts
- [x] Reach their location and find them (or recover their remains, if deceased)

#### Developments

- **Pre-campaign / Session 0:** Weary and Diane search unsuccessfully after the letters stop.
- **[[Travel & Lore for Weary]]:** Weary and Warrick discuss the disappearance without establishing their fate.

- **[[What the hell happened at Tangambalanga]] (Session 60):** Both parents are found alive in a magically secured cell beneath the keep. Finding them fulfills the objective; freeing them remains necessary.
- **[[Collin Fucks Me In-Game]] (Session 62):** Both parents are freed and explain their disappearance. Weary gives Ernon a sending stone to maintain contact.

- **[[Hit the Ground Running]] (Session 68):** The family reunites in the recovering Tangambalanga. The completed finding and rescue objectives are not reopened.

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
