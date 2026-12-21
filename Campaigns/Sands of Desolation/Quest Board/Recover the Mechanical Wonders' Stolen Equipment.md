---
type: Quest
subtype: Fetch
priority: 4
questNum: 4
date: 11-09-2026
campaign: Sands of Desolation
world: Astodan
fc-calendar: Sands of Desolation
gameDate: Not set
pixel-banner-flag-color: blue
fc-category: Quests
status: Completed
summary: Recovered the Mechanical Wonders' equipment and returned for the guild's reward and hemisphere analysis by Session 11.
tags: []
questGiver: "[[Drax]]"
assigned: "[[Cave Divers be Like]]"
people:
- "[[Drax]]"
- "[[Thrax]]"
- "[[Thornwick]]"
places:
- "[[Anvil's Flame]]"
- "[[Dwarven Forge]]"
organizations:
- "[[Mechanical Wonders]]"
mysteries:
- "[[Who Is Behind the Duergar Raids]]"
aliases: []
---
### [[Recover the Mechanical Wonders' Stolen Equipment]]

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
> > **Quest #:** `=this.questNum`
> >
> > **Aliases:** `INPUT[inlineList:aliases]`

#### Overview

In [[Campaigns/Sands of Desolation/Session Journal/Cave Divers be Like|Session 7]], Founders Drax and Thrax of the [[Worlds/Astodan/Organizations/Mechanical Wonders|Mechanical Wonders]] offered help examining Gideon's hemisphere if the party recovered stolen specialist mining equipment and opposed the duergar. **Completed by Session 11:** The equipment was recovered, the company returned to the guild, the reward was paid, and deeper artifact analysis occurred.

#### Progression

- [x] Learn of the stolen equipment and duergar raids ([[Campaigns/Sands of Desolation/Session Journal/Cave Divers be Like|Session 7]]).
- [x] Recover the missing mining equipment (known from [[Campaigns/Sands of Desolation/Session Journal/Falatir's Sacrifice|Session 9]]'s recap of the previous session).
- [x] **Return the recovered equipment** to the Mechanical Wonders (supported by the Session 12 recap of Session 11 and the guild reward).
- [x] Drax examined the hemisphere and identified its role as a half of a rejuvenation engine in Session 11.

#### Developments

- **[[Cave Divers be Like]] (Session 7):** The guild offered assistance in exchange for recovery of the mining equipment and help against the duergar raids.
- **[[Missed Session|Session 8]] / reported in [[Falatir's Sacrifice]] (Session 9):** Equipment reportedly recovered while Diane was absent; the missing session does not establish its exact recovery or delivery scene.
- **Session 9:** Thornwick acquires the extraordinary axe later identified as the [[Campaigns/Sands of Desolation/Other/Axe of the Dwarven Lords|Axe of the Dwarven Lords]], as corroborated by the Session 10 recap and subsequent player clarification. Whether this was the very battleaxe the guild described in S7 remains unverified.
- **[[Isabelle 2, Electric Boogaloo]] (Session 10):** The party defeats Baba Eris Whitewood; the result is corroborated by the next session's recap.
- **[[Amorphous Dreams]] (Session 11):** The party returns to the guild after defeating the hag and raiders. The guild pays seven bags of 500 gp each, and Drax conducts the deeper examination of the hemisphere. The original Session 12 recap also records that the stolen equipment was returned, supporting closure in S11.

#### Rewards

- **500 gp per adventurer:** seven bags containing 500 gp each were produced by the guild (**3,500 gp total**). Individual distribution beyond the recorded payment is not reconstructed.
- Promised cooperation fulfilled: Drax carried out the deeper examination and identified the hemisphere as the destructive half of an ancient rejuvenation engine.
- The guild mentioned a stolen battleaxe as conditional spoils if recovered. Thornwick acquired his [[Campaigns/Sands of Desolation/Other/Axe of the Dwarven Lords|Axe of the Dwarven Lords]] during the expedition, but identification with that particular stolen armory weapon is not established. Do not equate it with an independently confirmed guild reward.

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
> The equipment-recovery claim originates from Session 9 retrospective recap, not surviving Session 8 audio. Recovery is corroborated by the Session 9 retrospective recap; the Session 11 reward and analysis, together with the original Session 12 recap of the return, establish **Completed by Session 11**. The exact delivery scene and identity of the conditional battleaxe remain uncertain. Quest number 4 is retained as the verified stable register ID.
