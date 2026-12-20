---
type: Quest
subtype: Fetch
priority: 2
questNum: 2
date: 10-23-2026
campaign: What Lies Beneath
world: What Lies Beneath
fc-calendar: What Lies Beneath
fc-date:
  year: 0
  month: 0
  day: 0
pixel-banner-flag-color: blue
fc-category: Quests
status: Active
summary: "Return the artifact requested by Xurxus; Kiara now carries Xethra's duplicate while Xethra retains the original."
questGiver: "[[Xurxus]]"
assigned:
  - "[[Kiara Bashara]]"
  - "[[Revelar]]"
people:
  - "[[Kiara Bashara]]"
  - "[[Revelar]]"
places:
  - "[[Stal'hgite]]"
  - "[[Iron Hills]]"
organizations:
  - "[[Church of Xurxus]]"
mysteries: 
  - "[[The Mystery of the Stolen Artifact]]"
tags: []
aliases: []
---
### [[The Stolen Artifact]]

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

**[[Xurxus]]**, God of Balance, personally summoned **[[Kiara Bashara]]** and **[[Revelar]]** and entrusted them with recovering a stolen artifact.

Xurxus warned that the artifact could have extremely dire consequences if it fell into the wrong hands. The party found the original in Xethra's possession, but its full properties, how it came to be taken, and the danger it poses remain unknown. Kiara carries a duplicate of unknown magical equivalence.

The search originally led the companions to **[[Stal'hgite]]** and the Keeper of Knowledge in the **[[Iron Hills]]**. After traveling through Xethra's prison, the party returned beneath Xurxus's floating capital. The original retrieval mission has not been completed.

Kiara originally regarded the mission as a sacred duty and a chance to earn Xurxus's trust. Meeting Xethra has complicated that duty without causing Kiara to renounce her oath.

#### Progression

- [x] Receive the assignment from Xurxus.
- [x] Travel to Stal'hgite in the Iron Hills.
- [x] Visit the local tavern and ask about the Keeper of Knowledge.
- [x] Locate and speak with the Keeper of Knowledge.
- [x] Discover the artifact's identity and significance.
- [ ] Determine whether the artifact was stolen, how it moves, and who is responsible for its disappearance.
- [ ] Recover the stolen artifact.
- [ ] Return the artifact to Xurxus or his designated representatives.

#### Developments

##### Before Session 1

- Kiara and Revelar were independently chosen to undertake the mission.
- Both serve Xurxus, although their approaches to mercy and violence differ considerably.
- Goblins have been suggested as possible suspects, but their involvement is **unconfirmed**.
- Kiara believes the artifact may be small enough to transport and important on a kingdom-wide scale. These are her interpretations rather than verified facts.
- Revelar described the artifact as potentially volatile, but its actual properties are unknown.
- Their first lead is the Keeper of Knowledge, whom they must locate through inquiries in Stal'hgite.

##### Session 3 — [[Through the Eyes of Creation]]

The party found the original in [[Xethra]]'s possession. She identified [[Ethos]] as its sender and said it might help channel her power through openings in her prison. Xethra kept the original and created an apparently identical **duplicate**, which [[Kiara Bashara]] now carries. Kiara does not know the duplicate's full magical properties. The party returned to the forest beneath Xurxus's floating capital, but **has not yet presented the copy** to him or completed the retrieval assignment. Leave both recovery of the original and return to Xurxus unchecked; the quest remains **Active**.

#### Rewards

**Unknown.**

Kiara hopes that successfully completing this assignment will earn Xurxus's trust and eventually help her secure justice for [[Shayann]]. No specific reward has been promised.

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

##### Questions to Investigate

- What exactly is the stolen artifact?
- Why is it dangerous?
- Who stole it, and for what purpose?
- Who is the Keeper of Knowledge?
- Are goblins actually involved, or is this an assumption?
- Why did Xurxus choose Kiara and Revelar specifically?
- What consequences could follow if the artifact is not recovered?

##### Character Considerations

**Kiara:** She intends to fulfill the mission without compromising her Oath of Redemption. She believes suspected thieves should be offered the opportunity for mercy before violence becomes necessary.

**Revelar:** He is more pragmatic about using lethal force and may disagree with Kiara's approach. Nevertheless, both share the same assignment and devotion to Xurxus.

##### Session 1

- Located [[Darian Pageweather]], the Keeper of Knowledge, and learned that the artifact has appeared in multiple locations and may move unpredictably.
- Followed a tracking lead to a goblin cave, where a goblin leader displayed a small golden, runic circlet on a necklace.
- The artifact passed into the possession of a pale, many-faced aberration during the confrontation; the creature escaped.
- The party was displaced into an unfamiliar wasteland. **Recovery remains incomplete.**
- Darian's research collaborators, if any, remain unconfirmed.

##### Session 2 — [[The Things That Haunt Us]]

- Kiara used [[Locate Object]] in the Wasteland, briefly detecting the artifact racing toward the distant spire.
- The party moved in that direction, but the spell ended and the artifact was not recovered.
- The party encountered [[The Mind Gourger]] after individualized visions. Its possession of or relationship to the artifact is **not confirmed**.
- **Next lead:** Survive the encounter and determine whether the spire remains the best path to the artifact.
