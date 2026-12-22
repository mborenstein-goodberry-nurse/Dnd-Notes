---
type: Creature
subtype: NPC
date: 12-09-2026
world: Astodan
campaigns:
- Sands of Desolation
status: Alive
statusAsOf: '[[Lich, Please]]'
attitude: Helpful
location: '[[Hallowed Bastion]]'
home: null
origin: null
affiliations: []
relations:
- person: '[[Campaigns/Sands of Desolation/The Party/Phoebe|Phoebe]]'
  type: Companion’s caretaker
  certainty: Confirmed
aliases: []
summary: Phoebe’s Treant companion; parasite removed, with necrotized core tissue and permanent loss of 26 maximum HP.
portrait: null
tags: []
---
# Leshy

> [!fas-infobox|right] ✧ NPC Overview
> ```dataviewjs
> const portrait = dv.current().portrait;
> if (portrait) {
>   const path = typeof portrait === "string"
>     ? portrait.replace(/^\[\[|\]\]$/g, "")
>     : portrait.path;
>   const file = app.metadataCache.getFirstLinkpathDest(path, dv.current().file.path);
>   if (file) {
>     const img = dv.el("img", "", {
>       attr: { src: app.vault.getResourcePath(file), alt: dv.current().file.name }
>     });
>     img.style.width = "100%";
>     img.style.maxHeight = "260px";
>     img.style.objectFit = "contain";
>   }
> }
> ```
> *`=this.summary`*
>
> **Status:** `INPUT[inlineSelect(option(Unknown), option(Alive), option(Undead), option(Dead), option(Missing), option(Presumed Dead)):status]`
>
> **Status As Of:** `=this.statusAsOf`
>
> **Attitude**: `INPUT[inlineSelect(option(Unknown), option(Helpful), option(Friendly), option(Indifferent), option(Mixed), option(Unhelpful), option(Hostile)):attitude]`
>
> **Last Known Location:** `=this.location`
>
> **Aliases:** `INPUT[inlineList:aliases]`

## Description

A **treant** companion of [[Phoebe]], formerly a small shrub, now approximately 24–25 feet tall. He uses the Animal Companions module (player-confirmed). Phoebe affectionately calls him her son; this is not evidence of a separate child. In S88 he exhibits withered, undead-like characteristics as a parasite consumes him internally. In S89 Phoebe removes and kills the parasite, leaving unresolved necrotized tissue and a permanent loss of **26 maximum HP**, confirmed by Emily. No definitive undead transformation or further cure is established.

## Relationships & Affiliations
```dataviewjs
const current = dv.current();
const affiliations = current.affiliations ?? [];

if (affiliations.length) {
    dv.table(
        ["Organization", "Status", "Certainty", "Role"],
        affiliations.map(a => [
            a.organization ?? "-",
            a.status ?? "Unknown",
            a.certainty ?? "Unknown",
            a.role || "-"
        ])
    );
}
```
```dataviewjs
const current = dv.current();
const relations = current.relations ?? [];

if (relations.length) {
    dv.header(3, "Known Personal Relationships");

    dv.table(
        ["Person", "Relationship", "Certainty"],
        relations.map(r => [
            r.person ?? "-",
            r.type ?? "Unknown",
            r.certainty ?? "Unknown"
        ])
    );
}
```
```dataviewjs
const current = dv.current();

const worldPeople = dv.pages(`"Worlds/${current.world}/People"`);

const partyMembers = dv.pages('"Campaigns"')
    .where(p =>
        p.type === "Creature" &&
        p.subtype === "PC" &&
        p.world === current.world
    );

const people = [...worldPeople, ...partyMembers]
    .filter(p =>
        p.type === "Creature" &&
        ["NPC", "PC"].includes(p.subtype) &&
        p.file.path !== current.file.path
    );

const incoming = [];

for (const person of people) {
    for (const relation of person.relations ?? []) {
        const target = relation.person;
        if (!target) continue;

        const matches =
            target.path === current.file.path ||
            String(target) === current.file.name ||
            String(target) === `[[${current.file.name}]]`;

        if (matches) {
            incoming.push({
                person: person.file.link,
                type: relation.type ?? "Unknown",
                certainty: relation.certainty ?? "Unknown"
            });
        }
    }
}

if (incoming.length) {
    incoming.sort((a, b) =>
        a.person.path.localeCompare(b.person.path)
    );

    dv.header(3, "Referenced By");

    dv.table(
        ["Person", "Their Relationship", "Certainty"],
        incoming.map(r => [
            r.person,
            r.type,
            r.certainty
        ])
    );
}
```


## Related Quests
```dataviewjs
const current = dv.current();

// Search quests across campaigns.
const quests = dv.pages('"Campaigns"')
    .where(q =>
        q.type === "Quest" &&
        q.world === current.world
    );

// Normalize arrays, Dataview DataArrays, and single values.
function toArray(value) {
    if (value == null) return [];
    if (Array.isArray(value)) return value;
    if (typeof value.array === "function") return value.array();
    return [value];
}

// Resolve a wikilink or Dataview link to its actual file.
function resolveFile(value, sourcePath) {
    if (!value) return null;

    const raw = value.path
        ? value.path
        : String(value)
            .replace(/^!?\[\[|\]\]$/g, "")
            .split("|")[0];

    return app.metadataCache.getFirstLinkpathDest(
        raw,
        sourcePath
    );
}

const results = [];

for (const quest of quests) {
    const roles = [];

    // Check whether this NPC is the quest giver.
    const giver = resolveFile(
        quest.questGiver,
        quest.file.path
    );

    if (giver?.path === current.file.path) {
        roles.push("Quest Giver");
    }

    // Check general quest involvement.
    const involved = toArray(quest.people).some(value => {
        const file = resolveFile(value, quest.file.path);
        return file?.path === current.file.path;
    });

    if (involved && !roles.includes("Quest Giver")) {
        roles.push("Involved");
    }

    if (roles.length) {
        results.push({
            quest: quest.file.link,
            campaign: quest.campaign ?? "-",
            involvement: roles.join(", "),
            status: quest.status ?? "Unknown"
        });
    }
}

if (results.length) {
    results.sort((a, b) =>
        String(a.campaign).localeCompare(String(b.campaign)) ||
        a.quest.path.localeCompare(b.quest.path)
    );

    dv.table(
        ["Quest", "Campaign", "Involvement", "Status"],
        results.map(r => [
            r.quest,
            r.campaign,
            r.involvement,
            r.status
        ])
    );
}
```
```dataviewjs
const current = dv.current();

const matchesLink = (value, target) => {
    if (!value) return false;

    if (value.path) {
        const resolved = dv.page(value.path);
        return resolved?.file.path === target.file.path ||
               value.path === target.file.path;
    }

    const name = String(value)
        .replace(/^\[\[/, "")
        .replace(/\]\]$/, "")
        .split("|")[0];

    const resolved = dv.page(name);

    return resolved?.file.path === target.file.path ||
           name === target.file.name ||
           name === target.file.path;
};

const mysteries = dv.pages('"Campaigns"')
    .where(m =>
        m.type === "Mystery" &&
        Array.from(m.people ?? [])
            .some(person => matchesLink(person, current))
    )
    .sort(m => m.file.name, "asc");

if (mysteries.length) {
    dv.header(2, "Related Mysteries");

    dv.table(
        ["Mystery", "Campaign", "Status"],
        mysteries.map(m => [
            m.file.link,
            m.campaign ?? "-",
            m.status ?? "Unknown"
        ])
    );
}
```


## Campaign History & Knowledge


- **[[All the Homies love Garth the Guild Guard]] (Session 58):** Formerly a small shrub, now a large tree creature; rides atop the cart. Precise companion mechanics unknown.

- **[[Penny in the Air...]] (Session 81):** Scouts the Gilded Lands with Phoebe, reaching a dune overlooking the Necropolis.

- **[[The Penny Drops]] (Session 82):** Throws rubble toward the hostile dragon and advances toward the landing zone; reunites with the surviving party.

- **[[Dying for Pie]]** — Found chained in the larger coliseum, badly wounded; Phoebe begins freeing him.
- **[[Mother's Wrath]]** — Freed after taking 50 damage; fights alongside Phoebe, temporarily stabilizes his wound with a Constitution save of 28, suffers exhaustion, and throws Phoebe to the priest’s platform. Internal threat remains unresolved.

- **[[Krack a Lackin]] (Session 89):** Phoebe extracts and kills a bony termite-like undead parasite attempting to replace his core. **26 current and maximum HP** lost. Removed tissue was necrotized; reinsertion not possible. Residual necrosis removal remains unverified; later clarification confirms the maximum HP loss is permanent.

- **[[Campaigns/Sands of Desolation/Session Journal/Lich, Please|Lich, Please]] (Session 91):** Unable to fit through a doorway in Hallowed Bastion; remains outside that passage. Exact position afterward and removal of residual necrosis not established; permanent loss of 26 maximum HP remains.

## Additional Details

### Companion progression

| Property | Known value |
| --- | --- |
| Base creature | Treant |
| System | Animal Companions module |
| Attacks | Four (documented; exact action/resource limits not established) |
| Critical range | 19–20 |
| Known feat | [[Skill Expert]] (chosen skill/expertise not verified) |
| Height | Approx. 24–25 feet |
| Permanent injury (S89) | **−26 maximum HP** after parasite extraction; also lost 26 current HP at that event. Absolute HP and residual necrosis recovery unverified. |

Full statblock, feature levels and exact module version are not established. The S88 Constitution save of 28, exhaustion and wound stabilization are historical observations, not current scores or conditions. No definitive undead transformation or separate general Bestiary entry.

> [!warning]- Stage 2 — restricted supplemental evidence
> Emily confirms the 26 maximum HP loss from the S89 parasite extraction is permanent. This is a later player clarification; removal of residual necrosis and the circumstances of Leshy's captivity remain unresolved. Do not infer his absolute current/maximum HP or a separate cure. Source: [[Reconstruction/Sands of Desolation/Sources/DM & Player Clarifications/2026-12-14 Supplemental Text Clarifications - Owner Relay|December 14 owner-relayed clarifications]].
