---
type: Quest
subtype: Fetch
priority: 1
questNum: 13
date: 12-09-2026
campaign: Sands of Desolation
world: Astodan
fc-calendar: Sands of Desolation
gameDate: Not set
pixel-banner-flag-color: blue
fc-category: Quests
status: Active
summary: "Recover or destroy the stolen Rejuvenation Engine. Skeletor was its last established possessor in S57; current whereabouts and a safe method remain unknown. Queen Isabel reportedly wants it recovered."
tags: []
questGiver: '[[Narci]]'
assigned: '[[The Gay Clicker]]'
people:
- '[[Narci]]'
- '[[Queen Isabel]]'
- '[[Skeletor]]'
places:
- '[[Tree of Life]]'
organizations: []
mysteries:
- '[[The God of Undeath]]'
- '[[The Rejuvenation Engine''s Potential]]'
party: Shared
aliases: []
---
### [[Recover or Destroy the Orb]]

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


[[Narci]] identifies the stolen [[Rejuvenation Engine]] as one of two urgent problems following the siege. It is the assembled pair of hemispheres, not a separate orb or a verified means of healing the Wastes. Skeletor is its last established possessor; the current location, custody and safe recovery or destruction method are unverified.

#### Progression


- [ ] Locate the orb
- [ ] Determine a safe way to recover or destroy it
- [ ] Secure or destroy it

#### Developments


- **[[Lore Galore]] (Session 52):** The joined engine is entrusted to an elemental attendant for intended safekeeping at the Tree of Life; no established installation or use against the Wastes.
- **[[The Gay Clicker]] (Session 57):** The four-armed skeletal figure takes the engine through an arcane gate after wounding Narci. Mason retrospectively identifies the thief as [[Skeletor]]; the party’s recognition of him at the time is unverified. Narci directs its recovery or destruction.

- **[[Telephone with Emily (Missed Session)]] (Session 71):** Ben recalls with some confidence that Queen Isabel was informed of the encounter with Skeletor and the stolen orbs, and wanted them back. No recovery, destruction or change to Narci’s original objective is established.

**S90 checkpoint:** Retain Time-Critical, Shared, Other, and the campaign-wide Main Quest. The delivery objective ([[Deliver the Hemispheres to Queen Isabel]]) depends on recovery; destruction would require reassessment of that quest rather than fulfill delivery. Neither recovery nor destruction is confirmed.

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
