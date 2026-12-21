---
type: Creature
subtype: NPC
date: 11-18-2026
world: Astodan
campaigns:
- Sands of Desolation
status: Alive
statusAsOf: '[[Campaigns/Sands of Desolation/Session Journal/We Forget Consent|We Forget Consent]]'
attitude: Unknown
location: null
home: null
origin: null
affiliations: []
relations:
- person: '[[Worlds/Astodan/People/Guile|Guile]]'
  type: Associated Creator
  certainty: Player account (retrospective)
- person: '[[Worlds/Astodan/People/Iferit|Iferit]]'
  type: Fellow arch-being of Guile
  certainty: Player account (retrospective)
aliases: []
summary: Arch-being associated with Guile; appeared in a dream in Session 43 and described the shared system as a weapon
  unaware of its purpose.
portrait: null
tags: []
---
# Intrix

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

Intrix is a named entity associated with [[Worlds/Astodan/People/Guile|Guile]] in the surviving arch-being notes. In Session 43 Intrix appears in a dream as a multi-armed, multi-eyed being, addresses the Arthur/Damien/Soren collective as a weapon unaware of its nature, and offers to bring Graves to Helm. His exact powers and the extent of his authority were not established at that encounter.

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

- **[[Campaigns/Sands of Desolation/Session Journal/We Forget Consent|We Forget Consent]] (Session 43):** Dream encounter, corrected from Iferit by Emily. Addresses the collective and offers to arrange the meeting with Graves. Patronage was not established by the historical encounter itself.

## Additional Details

**Spelling:** Intrix follows the existing Arch Demon Notes and December 14 owner-relayed clarification. Historical alias evidence remains in the separate Other-type identity reference, not in public aliases.

**Historical classification:** The November 18 conversation was unclear; later restricted evidence resolves his subtype.

> [!warning]- ✧ Out-of-Character Knowledge
> *Retrospective world lore and earlier-campaign testimony. Not established as knowledge of the Sands party through Session 21.*
>
> **Creator association:** One of [[Worlds/Astodan/People/Guile|Guile]]'s two reported arch-beings, alongside [[Worlds/Astodan/People/Iferit|Iferit]]; reported by players and the earlier arch-being list.
>
> **DM interview limits:** At 10:45-11:45 of the November 18 recording, the group mentions Intrix, Iferit, demons and devils amid overlapping dialogue, but the specific name-to-type pairing is unclear. That exchange alone could not resolve the classification; see later restricted evidence.
>
> **Category origin:** Wiley said arch-beings were made by the Five and were the eldest members of their kinds (05:51-06:45). The dream encounter establishes contact with the Sands party, not physical whereabouts or patronage at that time.
>
> **Source:** [[Campaigns/Sands of Desolation/Other/Arch Demon Notes|Arch Demon Notes]]; [[Campaigns/Sands of Desolation/Player Knowledge & Theories/The Five Creators - Retrospective Working Notes|The Five Creators - Retrospective Working Notes]].

> [!warning]- Stage 2 — restricted supplemental evidence
> Emily’s text clarification identifies Intrix as the Archdevil of Guile and ruler of Hell, the less-good counterpart of [[Iferit]], with the two balancing one another in purpose. Their mechanical moral alignments are unknown. Quintex, the Unforgetting is Intrix’s concealment alias; preserve the historical presentation in [[Quintex, the Unforgetting]] without exposing it in public aliases. The voice report establishes that Intrix is the single patron of Arthur, Damien and Soren, appearing in three forms for their personalities; not every manifestation is individually identified. Intrix and Iferit once shared one body with fused souls and separated into individual bodies; explicitly unknown to all characters. Comparable to, but not established as identical to, Drax and Thrax’s shared identity and the trio’s experience.
>
> In the [[Reconstruction/Sands of Desolation/Grand Campaign Review/Private Encounter - The Trio in the Pirate Kingdom|restricted private encounter]], Intrix reconstructs Damien and Soren’s dispersed souls and links Arthur and Damien while Arthur is imprisoned within a mechanical construct. Intrix knows their pre-Xander identities, but has not revealed them. He hints Soren previously served as a Chosen of Hostility; do not infer a name or exact history. Source: [[Reconstruction/Sands of Desolation/Sources/DM & Player Clarifications/2026-12-14 Supplemental Text Clarifications - Owner Relay|December 14 owner-relayed clarifications]]; Emily’s December 14, 2026 voice report (paired TXT/SRT; one source).

> [!warning]- Private encounter chronology
> In [[Code Names for Gay Sex]] (S50), Soren’s unidentified patron speaks with him and requests secrecy. Later, [[The Unforgetting]] (S86.5) describes visions elicited by a figure calling himself Quintex and a permanent chest scar. The later restricted encounter clarifies the one patron, three forms, soul reconstruction and pre-Xander knowledge. The precise later encounter date and all individual manifestation identities are unconfirmed. This evidence does not change the public S43 checkpoint. Alive reflects the approved continued-survival presumption, not discovery by the party.
