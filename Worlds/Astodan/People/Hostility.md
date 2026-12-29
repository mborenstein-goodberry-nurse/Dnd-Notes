---
type: Creature
subtype: NPC
date: 11-18-2026
world: Astodan
campaigns:
- Sands of Desolation
status: Alive
statusAsOf: '[[Campaigns/Sands of Desolation/Session Journal/Lore Galore|Lore Galore]]'
attitude: Unknown
location: null
home: null
origin: null
affiliations: []
relations:
- person: '[[Worlds/Astodan/People/Guile|Guile]]'
  type: Fellow Creator
  certainty: Confirmed (retrospective cosmology)
- person: '[[Worlds/Astodan/People/Dread|Dread]]'
  type: Fellow Creator
  certainty: Confirmed (retrospective cosmology)
- person: '[[Worlds/Astodan/People/Vigor|Vigor]]'
  type: Fellow Creator
  certainty: Confirmed (retrospective cosmology)
- person: '[[Worlds/Astodan/People/Purity|Purity]]'
  type: Fellow Creator
  certainty: Confirmed (retrospective cosmology)
- person: '[[Worlds/Astodan/People/Havoc|Havoc]]'
  type: Associated arch-being
  certainty: Corroborated (Session 52; earlier title established by Session 23)
- person: '[[Campaigns/Sands of Desolation/The Party/Grayson|Grayson]]'
  type: Direct servant since the false lich’s defeat; not Chosen
  certainty: Confirmed in Session 91
aliases: []
summary: One of the Five Creators, associated with the Archdemon Havoc; Narci reports that Hostility is feeding off the
  crisis.
portrait: null
tags: []
---
# Hostility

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

One of the Five Creators, associated with the Archdemon Havoc; Narci reports that Hostility is feeding off the crisis. No direct encounter is established by this account.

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

No documented personal encounter with Hostility occurs in the reconstructed Sands sessions through Session 21. [[Worlds/Astodan/People/Havoc|Havoc]] and [[Campaigns/Sands of Desolation/Other/Havoc's Sword|Hero's Bane]] appear in the party history, but the divine hierarchy relating them to Hostility was learned outside those sessions.

- **[[Campaigns/Sands of Desolation/Session Journal/Lore Galore|Lore Galore]] (Session 52):** Narci reports that Hostility is feeding off the crisis. Weary recognizes the name from his sword; the exchange reinforces the association with [[Worlds/Astodan/People/Havoc|Havoc]] (A12, 01:34:00-01:34:40). No new direct encounter or physical whereabouts established.

- **[[Campaigns/Sands of Desolation/Session Journal/Lich, Please|Lich, Please]] (Session 91):** Grayson bears a new mark and confirms direct service to Hostility after defeating the false lich. No direct bodily appearance of Hostility or formal Chosen appointment occurs.

## Additional Details

**Knowledge boundary:** Do not imply that Weary or the party knew the identity of Hostility's arch-being when Hero's Bane was recovered.

**Unresolved in party knowledge:** Hostility’s appearance, wider relationships to mortals and identity of the current Chosen. Restricted S91 evidence identifies the incumbent; Grayson’s direct service does not establish a Chosen appointment.

**Session 52 knowledge:** Narci describes each of the greater forces as having an associated greater entity and Chosen. The forces cannot ordinarily intervene unless the fabric of existence is severely threatened (A12, 01:32-01:35). The specific earlier-campaign associations and creation chronology below retain their original retrospective provenance.

> [!warning]- ✧ Out-of-Character Knowledge
> *Retrospective world lore and earlier-campaign testimony. Earlier retrospective evidence; only the specific facts documented in the Session 52 history are now shared in-character knowledge.*
>
> **Domain (DM Wiley, 04:14-04:45):** Hostility embodies hostility and related concepts, including violence, war, and murder. Wiley specifically cautioned that this does not automatically mean the god is personally evil; these are concepts rather than a conventional moral alignment. Hostility is male by player correction.
>
> **Arch-being:** [[Worlds/Astodan/People/Havoc|Havoc]] is associated with Hostility and identified in earlier notes as an **Arch Demon**. The player expresses very high confidence in this relationship. Wiley separately affirmed in the November 18 recording (11:41-11:45) that Havoc is a demon; the transcript does not explicitly restate his patron at that moment.
>
> **Chosen (earlier retrospective checkpoint):** No confirmed identity at that time; see the S91 restricted update below.
>
> **DM-confirmed background:** DM Wiley confirmed during the November 18, 2026 PEAK conversation (05:51-06:45) that the Five made the arch-beings roughly 20-50 years after their own origins; this was an approximate estimate, not an exact date. Each arch-being is the eldest of its type. Chosen arose later from sentient beings. At 34:11-35:44, Wiley explained that the Five created other gods as buffers for mortal devotion, avoiding the additional power and competition that directly receiving worship might create. Nothing before the Five is established by recorded history (03:00-03:40).
>
> **Reference:** [[Campaigns/Sands of Desolation/Player Knowledge & Theories/The Five Creators - Retrospective Working Notes|The Five Creators - Retrospective Working Notes]].

**Status and scope (Stage 3):** Alive reflects the owner-approved continued-survival standard for an established Creator, not a new direct sighting. No unexplained location or alignment is assigned. Narci’s Session 52 testimony describes the greater forces and their Chosen; it does not establish that all gods, Chosen, vessels or patrons function identically.

> [!warning]- Restricted later evidence — former Chosen
> Intrix privately hints that Soren was formerly a Chosen of Hostility. His earlier identity and precise history of that service remain unconfirmed. The current holder is separately identified in restricted S91 evidence below. See [[Private Encounter - The Trio in the Pirate Kingdom]]. No public relationship row or title is inferred.

> [!warning]- Session 91 — Chosen succession (OOC)
> Wiley and Emily identify [[Graves Hellborne]], the Pirate King, as the incumbent Chosen. Emily explains the title is decided in a prescribed one-on-one battle to the death: the winner keeps or takes the title. Grayson serves Hostility directly and is a potential contender, not the current Chosen. No challenge has been issued. Emily’s written input and Wiley’s supplemental conversation are player-level evidence, not general party knowledge.
>
> *Source: [[Reconstruction/Sands of Desolation/Live Session Records/Session 91 - Reconstruction Record|Session 91 reconstruction record]].*

> [!warning]- Session 91.5 — historical mantle and December 29 follow-up (restricted)
> [[Campaigns/Sands of Desolation/Session Journal/The Weight of a Mantle|The Weight of a Mantle (Session 91.5)]]: [[Worlds/Astodan/People/Zayn Elrash|Zayn]] identifies [[Worlds/Astodan/People/Graves Hellborne|Graves Hellborne]] as Hostility’s Chosen and describes exposure to Hostility as progressively shaping the bearer. This corroborates the separately confirmed [[Campaigns/Sands of Desolation/Session Journal/Lich, Please|S91]] incumbent but not the precise takeover date or consequences of every action. Emily estimates a tenure of **100+ years**, unverified, and suspects a separate spell beyond the mantle. The clear cube is meant to bring clarity by shutting out other voices, not a confirmed mantle transfer. Preserve the prescribed one-on-one fight to the death; relinquishment routes and interaction with the cube remain uncertain.
>
> *Sources: [[Campaigns/Sands of Desolation/Session Journal/The Weight of a Mantle|The Weight of a Mantle (Session 91.5)]]; [[Reconstruction/Sands of Desolation/Sources/DM & Player Clarifications/2026-12-29 - Emily Session 91.5 Follow-Up.txt|Emily’s December 29 follow-up]]; [[Campaigns/Sands of Desolation/Player Knowledge & Theories/The Five Creators - Retrospective Working Notes|The Five Creators – Retrospective Working Notes]].*
