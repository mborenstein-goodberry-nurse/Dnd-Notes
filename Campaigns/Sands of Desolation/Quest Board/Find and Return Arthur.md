---
type: Quest
subtype: Fetch
priority: 4
questNum: 29
date: 12-13-2026
campaign: Sands of Desolation
world: Astodan
fc-calendar: Sands of Desolation
gameDate: Not set
pixel-banner-flag-color: blue
fc-category: Quests
status: Active
summary: 'Damien reports that Arthur, Damien and Soren are alive but imprisoned in the Pirate Kingdom; Diane promises aid. The exact location, captors and rescue route remain unverified.'
tags: []
questGiver: '[[Stan Callahan-Morgan]]'
assigned: '[[Campaigns/Sands of Desolation/Session Journal/All''s Well That Ends Well|All''s Well That Ends Well]]'
people:
- '[[Arthur Morgan]]'
- '[[Diane]]'
- '[[Weary]]'
- '[[Sprout]]'
- '[[Damien Castellanos]]'
- '[[Soren]]'
places: 
- "[[Arthur's Family Farm]]"
- "[[Sparrow]]"
- "[[Worlds/Astodan/Places/New Phyrexia|New Phyrexia (Pirate Kingdom)]]"
organizations: []
mysteries:
- '[[The Separation of Arthur, Damien and Soren]]'
party: Material Plane
aliases: []
---
### [[Find and Return Arthur]]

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

At Arthur's family farm, [[Diane]] and [[Weary]] tell [[Stan Callahan-Morgan]] about the events at Helm. [[Sprout]]'s continued existence raises doubts about Arthur's apparent death. Diane promises to do everything in her power to find Arthur and bring him home if he survives. Stan requests a written contract; Diane signs and Weary signs as collateral. The agreement is magical and non-fiendish; its penalties and exact binding mechanics are not established. The party's knowledge of Arthur's survival and whereabouts remains incomplete.

#### Progression

- [x] Make the agreement with Stan
- [x] Obtain a credible report of Arthur’s survival (Damien’s message; physical state not verified)
- [ ] Establish the trio’s precise whereabouts, captors and a safe rescue route
- [ ] Rescue Arthur, Damien and Soren if possible
- [ ] Bring Arthur home to Stan if possible

#### Developments

- **[[Campaigns/Sands of Desolation/Session Journal/All's Well That Ends Well|All's Well That Ends Well]] (Session 80):** Contract accepted by Diane and Weary. The radiant octopus at the well raises questions about Arthur; its identity is confirmed in player reconstruction, but the characters' knowledge and the manifestation's nature remain uncertain.

- **[[Krack a Lackin]] (Session 89):** Damien contacts Diane through her sending stone, asks for discreet help and reports that all three are locked in the Pirate Kingdom. Diane promises to come and asks for details; no reply follows. The party discusses resolving the Necropolis threat before leaving. No rescue route is chosen. The original agreement with Stan remains active; the rescue now concerns all three, although their exact physical circumstances and safe rescue route remain unverified. The Pirate Kingdom is [[Worlds/Astodan/Places/New Phyrexia|New Phyrexia]].

**S90 checkpoint:** Retain the original name and approved Side Quest priority. Diane’s promise and the reported captivity are not proof of rescue, successful return to Stan, or disclosure of any restricted trio evidence. The party discussed resolving the Necropolis threat first; no rescue expedition or precise location is established.

- **[[Campaigns/Sands of Desolation/Session Journal/Lich, Please|Lich, Please]] (Session 91):** In the post-session scene Diane reiterates that Arthur, Damien and Soren are in danger and need rescue, especially given their role in opposing planar convergence. Grayson proposes the Dwarven Forge; no agreed rescue route or further Sending reply.

> [!warning]- Preliminary private one-shot lead (OOC; December 2026)
> Emily describes Arthur inside a “redeemer” protective soul-shell and says beholder dream essence can disrupt the device via its open eye hole long enough for him to operate an eject lever. Mason confirms Diane and Weary retain [[Beholder Piss]]. A promising lead, **not yet verified or disclosed to the Material Plane party**; exact location, dose/form, access route, outcome and current captivity remain unknown. Do not check off the rescue step or change priority. See [[Reconstruction/Sands of Desolation/Sources/DM & Player Clarifications/2026-12 - Emily Preliminary One-Shot Texts.txt|Emily’s preliminary one-shot texts]] and [[Reconstruction/Sands of Desolation/Production Supplemental Updates/2026-12-27 - Production Supplemental Update|December 27 Production supplemental update]].

> [!warning]- Session 91.5 — fuller rescue account (restricted)
> [[Worlds/Astodan/People/Zayn Elrash|Zayn]] reports that he personally modified [[Campaigns/Sands of Desolation/Other/Arthur Morgan|Arthur]]’s wartime construct to protect his soul, and explains the beholder eye/dome and internal ejection mechanism. Only Arthur can operate that mechanism during disruption by [[Campaigns/Sands of Desolation/Other/Beholder Piss|Beholder Piss]]. The earlier written name Redeemer and lever remain reported, with the specific required quantity/form, access route, time window and resulting body unconfirmed. [[Campaigns/Sands of Desolation/The Party/Diane|Diane]] and [[Campaigns/Sands of Desolation/The Party/Weary|Weary]]’s reported fluid possession is a possible resource, not a confirmed transfer or dose. The plan has not been attempted; the Material Plane party has not been told the new details. Preserve the original public rescue request, quest metadata, priority, objectives and reward.
>
> *Sources: [[Campaigns/Sands of Desolation/Session Journal/The Weight of a Mantle|The Weight of a Mantle (Session 91.5)]]; [[Reconstruction/Sands of Desolation/Sources/DM & Player Clarifications/2026-12 - Emily Preliminary One-Shot Texts.txt|Emily’s preliminary one-shot texts]].*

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
