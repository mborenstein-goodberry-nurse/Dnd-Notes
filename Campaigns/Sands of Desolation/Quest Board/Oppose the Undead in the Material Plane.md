---
type: Quest
subtype: Neutralization
priority: 1
questNum: 16
date: 12-09-2026
campaign: Sands of Desolation
world: Astodan
fc-calendar: Sands of Desolation
gameDate: Not set
pixel-banner-flag-color: blue
fc-category: Quests
status: Active
summary: 'Oppose the spreading undead; the Necropolis expedition defeats a false lich and local opposition in S91, but the wider outbreak and missing army remain unresolved.'
tags: []
questGiver: '[[Narci]]'
assigned: '[[The Gay Clicker]]'
people:
- '[[Narci]]'
- '[[Xerac]]'
places:
- '[[Gilded Lands]]'
- '[[The Wastes]]'
- '[[Tangambalanga]]'
- '[[Weary''s Keep]]'
- '[[Hallowed Bastion]]'
organizations: []
mysteries:
- '[[The Necrotic Spires]]'
- '[[The Corruption of Weary''s Keep]]'
- '[[The Emptying Necropolis]]'
party: Material Plane
aliases: []
---
### [[Oppose the Undead in the Material Plane]]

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


Narci assigns the Material Plane group to oppose the undead in the Gilded Lands and Wastes while the other party addresses the planar connection.

#### Progression


- [x] Seek alliances ([[Unite the Griffin Empire]] completed; imperial support secured)
- [x] Identify and pursue the Necropolis expedition as the first regional response
- [ ] Determine how to stop the wider undead threat

#### Developments


- **[[The Gay Clicker]] (Session 57):** Narci explicitly assigns the broader objective to the Material Plane party.

- **[[Collin Fucks Me In-Game]]:** The Material Plane adventurers reclaim Weary’s Keep and the immediate necrotic corruption recedes. This local victory contributes to opposing the undead, but does not establish that the wider threat has ended. See [[Reclaim Weary's Keep]].

- **[[What Goes Up, Must Come Down]]–[[Telephone with Emily (Missed Session)]] (Sessions 70–71):** Queen Isabel promises imperial support; the liberation is completed. Isabel reports the dead spilling from the Necropolis and the party agrees to address it first. See [[Defeat the Necropolis]]. Wider undead threat remains active.

- **[[Campaigns/Sands of Desolation/Session Journal/Old Friends, New Allies|Old Friends, New Allies]] (Session 79):** Queen Isabel confirms that imperial forces and the Dwarven Forge have helped contain the undead, but the Gilded Lands remain overwhelmed. The party prioritizes [[Defeat the Necropolis]] and reaches Sparrow. The wider objective remains active.

- **[[Campaigns/Sands of Desolation/Session Journal/All's Well That Ends Well|All's Well That Ends Well]]–[[Campaigns/Sands of Desolation/Session Journal/The Penny Drops|The Penny Drops]] (Sessions 80–82):** The party crosses the western border of the Gilded Lands and reaches the dune overlooking Hallowed Bastion. An undead envoy identifies Xerac as its master and professes devotion to Skeletor. The expedition remains ongoing; the larger undead threat is not defeated.


- **[[Campaigns/Sands of Desolation/Session Journal/Daniel's Last Session|Daniel's Last Session]]–[[Campaigns/Sands of Desolation/Session Journal/The Scales Tip|The Scales Tip]] (Sessions 83–85):** The expedition enters Hallowed Bastion and discovers organized patrols, experimental infectious undead and magically controlled undead. Two Death Gems are destroyed, releasing imprisoned souls and ending Grayson’s immediate control effect. These are local successes within [[Defeat the Necropolis]]; no wider reduction in the undead offensive is confirmed.

- **[[Part of the Ship, Part of the Crew]]–[[Mother's Wrath]] (Sessions 86–88):** The party disperses Ol' Betsy’s shadow, frees Leshy and defeats the arena priest and gladiatorial opponents within [[Defeat the Necropolis]]. The priest uses gathered souls to revive undead. No wider reduction in the outbreak or victory over Xerac is established.

- **[[Krack a Lackin]] (Session 89)–[[Experimental Gloryholes]] (Session 90):** The expedition investigates the infusion forge and Level 4 laboratory, identifies stored corrupted faith used for rituals, infusion and experimentation, destroys security crystals and defeats a local experiment. These are local developments within [[Defeat the Necropolis]], not confirmation that the wider offensive has ended.

**S90 checkpoint:** [[Unite the Griffin Empire]] is completed; [[Defeat the Necropolis]] is the underway regional objective. [[Defeat the Hell Pit]] and [[Save Astofen]] are the second and third agreed regional objectives, not yet undertaken by the party. Their causal relationship to the wider undead outbreak is not established. Local containment and victories are not proof of defeating the overarching threat.

- **[[Campaigns/Sands of Desolation/Session Journal/Lich, Please|Lich, Please]] (Session 91):** False lich and its immediate forces defeated; no evidence the expected army or the broader offensive was stopped. Local success within [[Defeat the Necropolis]], not quest completion.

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
