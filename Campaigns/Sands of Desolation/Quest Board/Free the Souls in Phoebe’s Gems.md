---
type: Quest
subtype: Rescue
priority: 4
questNum: 15
date: 12-09-2026
campaign: Sands of Desolation
world: Astodan
fc-calendar: Sands of Desolation
gameDate: Not set
pixel-banner-flag-color: blue
fc-category: Quests
status: Active
summary: 'Find a means to give the imprisoned souls in Phoebe’s own gems rest; Necropolis Death Gems remain a possible lead, not completion.'
tags: []
questGiver: []
assigned: '[[Diamonds are a Girl''s Best Friend]]'
people: 
- "[[Phoebe]]"
- "[[Sir Alabaster]]"
- "[[Zonk]]"
places:
- '[[Griffin Home]]'
- '[[Hallowed Bastion]]'
organizations: []
mysteries:
- '[[The Necropolis Death Gems]]'
party: Material Plane
aliases: []
---
### [[Free the Souls in Phoebe’s Gems]]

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


Phoebe tells Zonk she wants to help the souls rather than trade them. [[Zonk]] suggests absolute sanctification and [[Sir Alabaster]], reportedly imprisoned. Zonk is an adviser, not a formal quest giver; the objective is Phoebe’s own. No release of Alabaster is established by Queen Isabel’s restoration. This is a self-directed side quest.

#### Progression


- [ ] Learn how absolute sanctification works
- [ ] Find a qualified practitioner
- [ ] Release the imprisoned souls safely

#### Developments


- **[[Diamonds are a Girl's Best Friend]]:** Objective established.

- **[[Campaigns/Sands of Desolation/Session Journal/The Scales Tip|The Scales Tip]] (Session 85):** Two embedded Death Gems in the Necropolis are shattered; the second releases holy souls that resist Grayson and depart toward Elysium, as recognized by Diane. This is a possible lead on freeing imprisoned souls, but the gems are not established as equivalent to Phoebe’s own gems, and none of her stored souls are confirmed freed.

- **[[Dying for Pie]]–[[Mother's Wrath]] (Sessions 87–88):** An undead priest is discussed as capable of trapping souls; it visibly gathers the souls of 50 ethereal skeletons to revive a fallen arena beast. This shows additional local soul manipulation, not a safe release method or equivalence with Phoebe’s gems. None of her stored souls are confirmed freed.

- **[[Experimental Gloryholes]] (Session 90):** The group destroys death crystals used in laboratory security and discovers stored energy from corrupted faith. Neither the equivalence of these crystals to Phoebe’s gems nor a safe release method is established. No crystal or fragment is confirmed collected; none of her stored souls are confirmed freed.

**S90 checkpoint:** The Necropolis Death Gems, undead priest and laboratory death crystals provide leads only. None is established as equivalent to Phoebe’s own gems. The player’s intention to try collecting a death crystal if possible is a prospective follow-up, not evidence of acquisition, a tested method or a completed quest. Keep all required progression unchecked.

- **[[Campaigns/Sands of Desolation/Session Journal/Lich, Please|Lich, Please]] (Session 91):** The group examines concentrated elemental energy in the throne-room crystals and Grayson retains a fragment. This is not verified as equivalent to the earlier Death Gems or Phoebe’s soul-containing gems; no safe release method or release of her souls established.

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
