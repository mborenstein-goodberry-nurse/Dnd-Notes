---
type: Quest
subtype: Other
priority: 2
questNum: 26
date: 05-01-2026
campaign: Sands of Desolation
world: Astodan
fc-calendar: Sands of Desolation
fc-date:
  year: 0
  month: 0
  day: 0
pixel-banner-flag-color: blue
fc-category: Quests
status: Active
reconstructionOriginalStatus: Active
summary: The party has reached a dune overlooking Hallowed Bastion after crossing the Gilded Lands and surviving an aerial emergency; investigate
  and stop Xerac and the undead threat. Entry into the city is not yet established.
tags: []
questGiver: '[[Queen Isabel]]'
assigned: '[[What Goes Up, Must Come Down]]'
people:
- '[[Xerac]]'
- '[[Qhira]]'
- '[[Nameless Tricorn Skeleton]]'
- '[[Skeletor]]'
places:
- '[[Gilded Lands]]'
- '[[Hallowed Bastion]]'
- '[[Griffin Home]]'
- '[[Sparrow]]'
- '[[Western Border Gate]]'
organizations: []
mysteries:
- '[[The Emptying Necropolis]]'
party: Material Plane
---
### [[Defeat the Necropolis]]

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

Queen Isabel reports that the dead are spilling from the Necropolis, identified by the party as [[Hallowed Bastion]], ruled by [[Xerac]]. The adventurers agree to confront this threat first as part of [[Oppose the Undead in the Material Plane]].

#### Progression

- [x] Travel to the Necropolis (reached the overlooking dune; not yet inside the city)
- [ ] Investigate the source and extent of the undead threat
- [ ] Defeat or otherwise stop the threat

#### Developments

- **[[What Goes Up, Must Come Down]] (Session 70):** The queen reports the undead outbreak, and the party agrees to address this first.

- **[[Campaigns/Sands of Desolation/Session Journal/Old Friends, New Allies|Old Friends, New Allies]] (Session 79):** Queen Isabel reports that the Gilded Lands are overwhelmed and northern undead are more organized than western attackers. She reiterates the Necropolis and its resident lich as the priority. The party leaves Griffin Home, reaches Sparrow to resupply, and Qhira joins seeking experimental materials. They have not yet reached the Necropolis.

- **[[Campaigns/Sands of Desolation/Session Journal/All's Well That Ends Well|All's Well That Ends Well]] (Session 80):** At the western border gate, a skeletal envoy identifying Xerac as its master offers conditional passage and threatens retaliation against aggression. Veldrin requests a meeting, but does not accept the condition that the party surrender their flesh and join the undead. No alliance or safe entry is secured.
- **[[Campaigns/Sands of Desolation/Session Journal/Penny in the Air...|Penny in the Air...]]–[[Campaigns/Sands of Desolation/Session Journal/The Penny Drops|The Penny Drops]] (Sessions 81–82):** Phoebe and Leshy scout to a dune overlooking the sunken city. The rest of the party survives the storm and aerial battle and reunites there. The approach is complete, but they have not entered the Necropolis or stopped the outbreak.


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
