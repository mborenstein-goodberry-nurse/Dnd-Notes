---
type: Quest
subtype: Restoration
priority: 4
questNum: 21
date: 12-09-2026
campaign: Sands of Desolation
world: Astodan
fc-calendar: Sands of Desolation
pixel-banner-flag-color: blue
fc-category: Quests
status: Completed
summary: "Completed in Session 62: cleared the immediate threat from Weary’s Keep, freed Ernon and Divari Quest and reclaimed the keep. Wider corruption and recovery remain separate."
tags: []
questGiver: []
assigned: '[[What the hell happened at Tangambalanga]]'
people:
- '[[Weary]]'
- '[[Diane]]'
- '[[John Athen]]'
- '[[Ernon Quest]]'
- '[[Divari Quest]]'
- '[[Wraith King]]'
- '[[Collin Moore]]'
places:
- '[[Tangambalanga]]'
- '[[Weary''s Keep]]'
organizations: []
mysteries:
- '[[The Corruption of Weary''s Keep]]'
- '[[The Disappearance of Weary''s Family]]'
- '[[Collin Moore''s Allegiance]]'
party: Material Plane
gameDate: Not set
aliases: []
---
### [[Reclaim Weary's Keep]]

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

After [[John Athen]] reports attacks and starvation in [[Tangambalanga]], [[Weary]] promises to investigate and help. He holds a claim to [[Weary's Keep]] through the Throne card. Finding his parents imprisoned beneath it in S60 (completing [[Find Weary's Family]]) gives him an immediate rescue objective. The party seeks to clear the immediate undead threat, free the captives and secure the keep. This does not require identifying the ultimate cause of the corruption or restoring the whole town.

#### Progression

- [x] Investigate the keep and locate the source area of the attacks
- [x] Locate the imprisoned parents
- [x] Defeat the Wraith King
- [x] Survive Collin’s assault and end the immediate threat
- [x] Free Ernon and Divari Quest and reclaim the keep

#### Developments

- **[[What the hell happened at Tangambalanga]] (Session 60):** Weary is recognized as Lord Quest, promises to help the town, and finds his parents. The cell resists attempts to free them.
- **[[Battle for Weary's Keep]] (Session 61):** The Wraith King is defeated, but the necrotic leak and imprisonment are not yet resolved.
- **[[Collin Fucks Me In-Game]] (Session 62):** Collin betrays the party and retreats after divine intervention. Diane restores Weary to life. The immediate corruption recedes, the parents are freed, and the DM confirms the keep has been reclaimed. Completed.
- **[[Hit the Ground Running]] (Session 68):** The family reunites as the lands of Tangambalanga recover. The completed rescue/reclamation is distinct from broader town recovery and the unresolved source of the corruption.

#### Rewards

Weary gains possession of his keep and reunites with his parents. No promised external reward is established.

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
> Self-directed objective reconstructed from the promise to help John Athen and the subsequent promise to free the parents in Session 60. No formal NPC assignment or known in-game date is inferred. Priority 4 is an editorial classification of this personal side quest; quest number 21 reflects the sequential numbering restored in Batch 21 (originally registered as 51). The broader town recovery is not claimed complete.
