---
type: Creature
subtype: NPC
date: 04-30-2026
world: Astodan
status: Alive
attitude: Mixed
aliases:
- Lunatir
- Lunatari
tags: []
summary: Goddess of magic, illusions, knowledge and trickery; Weary’s established patron.
campaigns:
- Sands of Desolation
statusAsOf: '[[Part of the Ship, Part of the Crew]]'
location: null
home: null
origin: null
affiliations: []
relations:
- person: '[[Campaigns/Sands of Desolation/The Party/Weary|Weary]]'
  type: Devotee and recipient of patron influence
  certainty: S58 public disclosure
portrait: null
---
# Lunitari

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

**Lunitari** (spelled L-U-N-I-T-A-R-I aloud by the DM in S6) identified herself as a goddess associated with magic, illusions, knowledge and trickery. She responded to Weary’s Wild Magic surge and their connection was discussed openly in Session 58. Her relationship with Weary includes assistance and reprimands; her exact divine nature and mechanics remain unverified.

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
        String(q.status ?? "").trim().toLowerCase() !== "undiscovered" &&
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

- **Session 6:** First contact following Weary’s neutral Wild Magic surge; private encounter, recorded below. Canonical spelling Lunitari is established in B10; Lunatir and Lunatari are retained aliases.

- **[[All the Homies love Garth the Guild Guard]] (S58):** Weary and Diane openly explain their respective patron/deity connections, including Weary’s initial Wild Magic encounter. This does not imply disclosure of every private conversation.

- Further private interactions and associated developments are preserved below.

## Additional Details


> [!warning]- ✧ Out-of-Character Knowledge
> *Player-only information. Record the source of each revelation and do not treat it as party knowledge.*

> [!note]- OOC later progression evidence
> See [[Reconstruction/Sands of Desolation/Batch Records/Batch 12 - Reconstruction Record#Source 10|Batch 12 supplemental evidence]] for player-confirmed later multiclass/patron information. Exact timing remains unverified; the historical checkpoint is unchanged.

> [!warning]- Private knowledge — Weary; encounters and instructions
> **S6:** A vision of an apparently older Diane and future domestic life ends when Weary objects to the illusion. Lunitari reveals herself as a tall woman in red robes with gold-orange trim; his apparent purple skin in the illusion is not a real transformation. The DM’s neutral patron surge classification does not establish nine-point alignment or prior worship.
> 
> **[[A Rest Before Battle]] (S32):** Reprimands lack of devotion; grants a second chance, asks him to cultivate magic and show her his best spell the next time they meet.
> 
> **[[We Forget Consent]] (S43):** Warns of a crossroads expected in two days, suggests summoning Joseph Caldwell to tip the scales, and warns of a dragon attack on Diane and the party. Weary invites Joseph in S44; Joseph attends and survives S47. The purpose and effect of his presence remain unresolved.
> 
> **S69:** Weary interprets events as a dream possibly related to Lunitari after his amnesia; this is not proof of her involvement.
> 
> **[[Part of the Ship, Part of the Crew]] (S86):** Questions his loyalty, says he is her champion to bring order to chaos and allow chaos to burn itself into something greater. His conduct threatens her influence and ability to help. She requests greater devotion, maintaining long-rest Religion checks, more use of Wild Magic surges, making her proud, and ceasing to die. She warns that she may need another servant or a rite to bring order, but no replacement or specific additional mission is established. Gives [[Lunitari's Opal Pendant]], warning that another claiming it could receive his powers. The detailed mechanics remain in that item note.
> 
> **S88–90:** Later demonstrations of the pendant culminate in S90, when Weary discharges the stored negative surge as raw energy to empower Counterspell, leaving the pendant empty. The alternative redirection to a counterspelled target is proposed, not demonstrated. No new divine encounter is established by the ensuing Religion check or Dexterity surge.
> 
> Champion here does not establish a Chosen role of one of the Five. Mixed reflects aid, reprimands and threatened replacement. The prior Chaotic Good metadata was unsupported; exact alignment is unconfirmed.
