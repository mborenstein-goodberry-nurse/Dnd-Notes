---
type: Quest
subtype: Lore
priority: 2
questNum: 8
date: 12-03-2026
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
summary: Seek recognition of Isabel as queen from the successor kingdoms of Sirvana.
tags: []
questGiver: '[[Worlds/Astodan/People/Giles McCreedy|Giles McCreedy]]'
assigned: '[[Campaigns/Sands of Desolation/Session Journal/We Invent Consent|We Invent Consent]]'
people:
- '[[Campaigns/Sands of Desolation/The Party/Isabelle|Isabelle]]'
- '[[Worlds/Astodan/People/Giles McCreedy|Giles McCreedy]]'
places:
- '[[Worlds/Astodan/Places/Sirvanna|Sirvanna]]'
- '[[Worlds/Astodan/Places/Goldsmare|Goldsmare]]'
- '[[Worlds/Astodan/Places/Arbiters of Reason|Arbiters of Reason]]'
- '[[Worlds/Astodan/Places/Sun Home|Sun Home]]'
- '[[Worlds/Astodan/Places/Resurgence|Resurgence]]'
- '[[Worlds/Astodan/Places/The Dominion|The Dominion]]'
- '[[Worlds/Astodan/Places/Templars of Fate|Templars of Fate]]'
organizations: []
mysteries: []
---
### Reunite the Kingdom of Sirvana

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
> > **Quest #:** `=this.questNum`

#### Overview

[[Worlds/Astodan/People/Giles McCreedy|Giles McCreedy]] recognizes [[Campaigns/Sands of Desolation/The Party/Isabelle|Isabelle]] as queen. The party learns her old title may enable diplomatic reunification of the former kingdom.

#### Progression

- [x] Learn that reunification is possible.
- [ ] Seek recognition from [[Worlds/Astodan/Places/Arbiters of Reason|Arbiters of Reason]]
- [ ] Seek recognition from [[Worlds/Astodan/Places/Sun Home|Sun Home]]
- [ ] Seek recognition from [[Worlds/Astodan/Places/Resurgence|Resurgence]]
- [ ] Seek recognition from [[Worlds/Astodan/Places/The Dominion|The Dominion]]
- [ ] Seek recognition from [[Worlds/Astodan/Places/Templars of Fate|Templars of Fate]]
- [ ] Seek recognition from the main cluster, including [[Worlds/Astodan/Places/Sirvanna Proper|Sirvanna Proper]] (individual target inferred from the cluster; verify in play).

[[Worlds/Astodan/Places/New Phyrexia|New Phyrexia]] (Pirate Kingdom) is excluded, as confirmed by Wiley.

#### Developments

- **[[Campaigns/Sands of Desolation/Session Journal/We Invent Consent|We Invent Consent]] (Session 42):** Quest originates at Loins Tavern; no recognition from successor kingdoms confirmed yet.

#### Rewards

Unknown.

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
> The September 5 handwritten account and original journal, together with the player’s retrospective clarification, establish the reunification quest in Session 42. The successor kingdoms are likely diplomatic objectives, not confirmed pledges. Wiley confirms the main cluster is required and the Pirate Kingdom is excluded. Individual targets derive from the existing notes. See [[Reconstruction/Sands of Desolation/Sources/DM & Player Clarifications/2026-12-04 and 05 Batch 12 Supplemental Clarifications|December 4–5 supplemental clarifications]].
