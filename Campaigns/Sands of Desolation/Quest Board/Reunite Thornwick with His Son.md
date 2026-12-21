---
type: Quest
subtype: Rescue
priority: 4
questNum: 10
date: 12-08-2026
campaign: Sands of Desolation
world: Astodan
fc-calendar: Sands of Desolation
gameDate: Not set
pixel-banner-flag-color: blue
fc-category: Quests
status: Active
summary: Reach Thornwick’s son and reunite with him. Two spires are destroyed, meeting the condition for a promised secret city entrance; the son’s whereabouts and condition remain unverified.
tags: []
questGiver: []
assigned: null
people:
- '[[Thornwick]]'
- '[[Damien Castellanos]]'
- '[[Chalar-Nali]]'
- '[[Frell]]'
- '[[Slick]]'
- '[[Johnwick Nightshade]]'
places:
- '[[Shadowfell (Astodan)]]'
- '[[City of Brass (Shadowfell)]]'
- '[[Ember''s Rest]]'
organizations: []
mysteries:
- '[[Where Is Thornwick''s Son]]'
party: Shadowfell
aliases: []
---
### [[Reunite Thornwick with His Son]]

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

Thornwick seeks a reunion with his son, [[Johnwick Nightshade]]. Learning the son’s whereabouts and circumstances belongs to the related mystery; the quest is to achieve the reunion itself.

#### Progression

- [x] Establish that Thornwick has a son
- [x] Obtain a vision of his son alive at the time of scrying
- [x] Obtain the Efreeti’s intervention changing his son’s heart
- [ ] Verify the sensed presence and reach his son
- [ ] Reunite with his son


#### Developments

- **[[Falatir's Sacrifice]] (Session 9):** Thornwick learns he has a son.
- **[[Amorphous Dreams]] (Session 11):** Thornwick recovers a memory connected to his son.
- **Session 13 — [[We find Thornwick's Son]]:** Diane’s scrying reveals the son in an unidentified castle.
- **Session 50 — [[Code Names for Gay Sex]]:** The Efreeti changes his son’s heart to accept Thornwick as his father. Location, safety and reunion are unconfirmed.
- **[[The Shadows Loom]] (Session 64):** Thornwick senses his son apparently chained in a keep within the distant city and resolves to rescue him.
- **[[Castlevania]] (Session 65):** Thornwick says he made an open-ended efreeti pact to obtain the power to rescue his son; no price is known to him. Frail supplies a possible route into the city. The son has not been reached.


- **[[Waffles cries after a rock]] (Session 66):** [[Damien Castellanos|Damien]] promises to help Thornwick find his son in return for his earlier assistance.
- **[[Rest in Embers]] (Session 67):** [[Chalar-Nali]] has not seen his son; her assistance may provide a route into the city. No new confirmed location or reunion.

- **[[Campaigns/Sands of Desolation/Session Journal/Back from the Break!|Back from the Break!]] (Session 75):** The Fox claims the son wants to see Thornwick, has lost his mouth and legs, and has changed since the earlier Wish. Thornwick vows to erase the Fox from every plane. The claims are unverified; no reunion occurs.
- **[[Campaigns/Sands of Desolation/Session Journal/Skull and Bones|Skull and Bones]] (Session 76):** The party reiterates that destroying two spires is necessary to obtain a secret route into the castle where they believe the son is held. The speaker who promised the route is unclear.

- **[[Campaigns/Sands of Desolation/Session Journal/A Change of Feathers|A Change of Feathers]] (Session 77):** Frell and Slick offer help destroying the northern spire and information about a secret entrance afterward.
- **[[Campaigns/Sands of Desolation/Session Journal/Quicky Licky Thornwicky|Quicky Licky Thornwicky]] (Session 78):** The second spire is destroyed, satisfying the condition. Thornwick asks the party to save his son if he dies. The entrance itself is not yet revealed, and no reunion occurs. [[Destroy the Spires]] is Completed; the access and reunion objectives remain separate.

**S90 checkpoint:** The sensed location and the Fox’s claims are leads, not proof. Thornwick’s related vow against the Fox is not a separate established quest. Damien’s reciprocal offer remains documented at S66; his later reported captivity is tracked in [[Find and Return Arthur]], without implying that either party or Thornwick received that message.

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
