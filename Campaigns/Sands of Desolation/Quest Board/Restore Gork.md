---
type: Quest
subtype: Restoration
priority: 4
questNum: 11
date: 12-08-2026
campaign: Sands of Desolation
world: Astodan
fc-calendar: Sands of Desolation
gameDate: Not set
pixel-banner-flag-color: blue
fc-category: Quests
status: Active
summary: "Recover Gork’s soul and restore him if possible. His body was last observed with the Material Plane party in S68; companions across both parties remain invested."
tags: []
questGiver: []
assigned: null
people:
- '[[Gork]]'
- '[[Ozzy]]'
- '[[Thornwick]]'
places:
- '[[Gaia''s Cradle]]'
- '[[Crownsburrow]]'
organizations: []
mysteries:
- '[[Gork’s Soul]]'
party: Shared
aliases: []
---
### [[Restore Gork]]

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

The party wants to restore Gork if possible, as a side quest. His body is being preserved and treated; the soul’s recipient, location and means of recovery remain unknown.

#### Progression

- [x] Retain Gork’s body
- [ ] Determine a viable means of recovering his soul
- [ ] Recover his soul
- [ ] Restore Gork to life

#### Developments

- **Session 47 — [[Zach Dies Again]]:** Gork’s soul is exchanged for Ozzy’s return.
- **Sessions 50–52:** His body survives the fire and receives burn treatment. No soul recovery or resurrection is confirmed.
- **Session 68 — [[Campaigns/Sands of Desolation/Session Journal/Hit the Ground Running|Hit the Ground Running]]:** The Material Plane party still transports [[Worlds/Astodan/People/Gork|Gork]]’s unresponsive body at [[Worlds/Astodan/Places/Crownsburrow|Crownsburrow]] and seeks someone able to help. No soul recovery, viable method or completed objective is established. This is the last confirmed custody of the body, not proof of where it is now. The quest is Shared because Ozzy and Thornwick remain invested while the Material Plane party has been preserving the body and seeking help.

**S90 checkpoint:** The recipient and location of the exchanged soul are unknown. The player recalls that a resurrection would not work, but the reason, exact timing and whether that limitation is permanent are unverified. No successful restoration or abandonment is established.

> [!warning]- Session 91 supplemental evidence (OOC)
> Wiley identifies Gork as still in a soul stone at the former casino ([[Worlds/Astodan/Places/The Demon Royale|The Demon Royale]]), guarded by a lieutenant of Hell. Grayson reportedly could not retrieve it. The physical body and soul are separate; no means of retrieval, recovery or restoration completed.
>
> *Source: [[Reconstruction/Sands of Desolation/Live Session Records/Session 91 - Reconstruction Record|Session 91 reconstruction record]].*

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
