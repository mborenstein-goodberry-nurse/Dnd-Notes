---
type: Quest
subtype: Restoration
priority: 4
questNum: 24
date: 12-10-2026
campaign: Sands of Desolation
world: Astodan
fc-calendar: Sands of Desolation
pixel-banner-flag-color: blue
fc-category: Quests
status: Active
summary: Help Waffles regain his desired form and autonomy; destroying the first spire restored one leg, but the underlying affliction persists.
tags: []
questGiver: null
assigned: '[[Waffles cries after a rock]]'
people:
- '[[Waffles]]'
- '[[Aldren]]'
- '[[The Fox]]'
places:
- '[[Shadowfell (Astodan)]]'
organizations: []
mysteries:
- '[[Waffles'' Affliction]]'
party: Shadowfell
gameDate: Not set
aliases: []
---
### [[Restore Waffles' Form]]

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

[[Aldren]] vows to find a way to restore [[Waffles]] to the form he desires and to prevent him becoming one of [[The Fox]]’s minions. This is Aldren’s personal commitment, not a formal party-wide commission. Waffles promises to follow Aldren’s lead when confronting the Fox. No complete restoration method has been identified; the first spire’s destruction produces partial recovery from the later mobility injury.

#### Progression

- [x] Establish Aldren’s commitment
- [ ] Identify a viable means of restoration
- [ ] Help Waffles regain his desired form
- [ ] Protect Waffles from being made a minion of the Fox

#### Developments

- **[[Waffles cries after a rock]] (Session 66):** Waffles recounts his transformation to a small group, and Aldren promises to help. Waffles is unsure whether he can resist the Fox’s control.
- **[[Rest in Embers]] (Session 67):** Chalar-Nali warns that active Fox curses may make individuals susceptible to Light Bombs. Applicability to Waffles is unknown.

- **[[Campaigns/Sands of Desolation/Session Journal/Here comes Trouble, and make it Double|Here comes Trouble, and make it Double]] (Session 72):** The Fox severs Waffles’ ability to use his legs through soul-linked magic; they are physically present but magically/spiritually disconnected. Damien constructs braces permitting half-speed movement; snake form remains mobile.
- **[[Campaigns/Sands of Desolation/Session Journal/Back from the Break!|Back from the Break!]] (Session 75):** The destruction of the first spire restores use of Waffles’ right leg. His left remains unusable. This is partial recovery, not restoration of his desired form or proof that his binding has ended.

**S90 checkpoint:** Right-leg mobility returned in S75; the left remains impaired on the available evidence. This later mobility injury and partial recovery differ from the original objective of restoring Waffles’ desired form. Neither original-form restoration nor release from the Fox’s influence is established. Aldren’s help is a voluntary promise, not a formal quest assignment.

#### Rewards

Personal restoration and autonomy; no external reward promised.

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

The investigative questions about Waffles’s curse are tracked separately in [[Waffles' Affliction]]. Do not assume his prior bargain or the DM’s private clarification was disclosed to the wider party.

