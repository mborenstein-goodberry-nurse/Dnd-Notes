---
type: Quest
subtype: Rescue
priority: 2
questNum: 25
date: 05-01-2026
campaign: Sands of Desolation
world: Astodan
fc-calendar: Sands of Desolation
gameDate: Not set
pixel-banner-flag-color: blue
fc-category: Quests
status: Completed
reconstructionOriginalStatus: Completed
summary: The genuine Queen Isabel was located and freed from her concealed antimagic prison in Session 70.
tags: []
questGiver: []
assigned: '[[What Goes Up, Must Come Down]]'
people:
- '[[Queen Isabel]]'
- '[[Alaric]]'
- '[[Diane]]'
- '[[Phoebe]]'
- '[[BearCrest]]'
places:
- '[[Isabel''s Castle]]'
- '[[Griffin Empire]]'
organizations: []
mysteries:
- '[[Queen Isabel''s Transformation]]'
party: Material Plane
aliases: []
---
### [[Return Queen Isabel]]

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

After [[Survive and Defeat Biara]], the adventurers search for the genuine [[Queen Isabel]], locate her hidden prison, and release her from the antimagic cage.

#### Progression

- [x] Defeat Biara
- [x] Locate the genuine queen
- [x] Open the concealed prison and release Isabel
- [x] Restore Isabel to her royal role

#### Developments

- **[[What Goes Up, Must Come Down]] (Session 70):** Alaric lends a necklace; Diane locates Isabel, Phoebe lights the braziers, and the cage key is recovered. Isabel is freed and promises imperial support. Completed.
- **[[Telephone with Emily (Missed Session)]] (Session 71):** Isabel hosts a feast and briefs Isabelle; this corroborates her resumed royal role. The imperial pledge and S71 near-castle clearance are documented in [[Unite the Griffin Empire]].

#### Rewards

[[Griffin Empire]] support promised by Queen Isabel; see [[Unite the Griffin Empire]].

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

See [[Worlds/Astodan/History/Restoration of Queen Isabel|Restoration of Queen Isabel]] for the wider political chronology and recovery checkpoint in S79. Releasing the genuine queen in S70 fulfilled this rescue objective; full restoration of every institution is not a condition for the quest's completion.
