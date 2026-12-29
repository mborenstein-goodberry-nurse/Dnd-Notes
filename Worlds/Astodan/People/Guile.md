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
- person: '[[Worlds/Astodan/People/Dread|Dread]]'
  type: Fellow Creator
  certainty: Confirmed (retrospective cosmology)
- person: '[[Worlds/Astodan/People/Hostility|Hostility]]'
  type: Fellow Creator
  certainty: Confirmed (retrospective cosmology)
- person: '[[Worlds/Astodan/People/Vigor|Vigor]]'
  type: Fellow Creator
  certainty: Confirmed (retrospective cosmology)
- person: '[[Worlds/Astodan/People/Purity|Purity]]'
  type: Fellow Creator
  certainty: Confirmed (retrospective cosmology)
- person: '[[Worlds/Astodan/People/Iferit|Iferit]]'
  type: Associated arch-being
  certainty: Player account (retrospective)
- person: '[[Worlds/Astodan/People/Intrix|Intrix]]'
  type: Associated arch-being
  certainty: Player account (retrospective)
aliases: []
summary: One of the Five Creators, described by Narci as operating in the shadows; Kona apparently received communication
  in Session 43.
portrait: null
tags: []
---
# Guile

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

One of the Five Creators, described by Narci as operating in the shadows; Kona apparently received communication in Session 43. The earlier apparent communication to Kona is recorded below; no physical appearance or location is established.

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

No Guile encounter is documented in reconstructed Sands of Desolation Sessions 0-21. The player recalls meeting Guile in an earlier Astodan-series campaign; its precise date and circumstances have not been recovered.

- **[[Campaigns/Sands of Desolation/Session Journal/We Forget Consent|We Forget Consent]] (Session 43):** Kona apparently receives communication; content unknown. Intrix is identified as the dream visitor and one of Guile’s associated arch-beings; exact subtype was not known from the Session 43 encounter.

- **[[Campaigns/Sands of Desolation/Session Journal/Lore Galore|Lore Galore]] (Session 52):** Narci describes Guile as operating in the shadows and says his relative age is uncertain (A12, 01:34:55-01:35:15). This does not establish that he is the oldest, youngest, or leader.

## Additional Details

**Scope:** No confirmed physical appearance or residence. Alive is a continued-survival presumption, not a direct sighting. Kona apparently receives communication in Session 43; direct contact is not established.

**Knowledge boundary:** Guile's role within the Five and the identities of his Chosen and arch-beings are retrospective knowledge, not an in-character discovery by Session 21.

**Session 52 knowledge:** Narci describes each of the greater forces as having an associated greater entity and Chosen. The forces cannot ordinarily intervene unless the fabric of existence is severely threatened (A12, 01:32-01:35). The specific earlier-campaign associations and creation chronology below retain their original retrospective provenance.

**Chosen count unresolved:** Narci describes the normal grant of power to one prepared individual (A12, 01:32). The retrospective account of two Chosen for Guile remains attributed to players. S91 restricted evidence further supports multiple Chosen; their exact count, identities and selection rules remain unconfirmed.

> [!warning]- ✧ Out-of-Character Knowledge
> *Retrospective world lore and earlier-campaign testimony. Earlier retrospective evidence; only the specific facts documented in the Session 52 history are now shared in-character knowledge.*
>
> **Identity and domain (DM Wiley, 04:01-04:45):** Guile is one of the Five. Wiley specifically connected Guile with guile, cunning, and slyness. The Five embody concepts and feelings, not a tidy division into good and evil.
>
> **Standing among the Five (player clarification, November 18, 2026):** Guile is **not the eldest** and is **not an established leader** of the Five. The player tentatively recalls that Guile listens carefully to the other creators before making decisions; this behavior is not a formal rank. The recording opening is too fragmented to establish a separate in-world creator; its unnamed-creator reference may have been out-of-universe.
>
> **Chosen and arch-beings (player/fellow-player account):** Guile reportedly has **two Chosen**, associated with his preference for considering more than one mind before deciding. The exact identities are not confirmed; a prior discussion floated **Jordi** as a possibility, not a fact. Guile has two associated arch-beings: [[Worlds/Astodan/People/Iferit|Iferit]] and [[Worlds/Astodan/People/Intrix|Intrix]]; identities are based on earlier player notes, and Intrix’s type was unverified in these earlier notes; see the restricted later evidence.
>
> **DM-confirmed background:** DM Wiley confirmed during the November 18, 2026 PEAK conversation (05:51-06:45) that the Five made the arch-beings roughly 20-50 years after their own origins; this was an approximate estimate, not an exact date. Each arch-being is the eldest of its type. Chosen arose later from sentient beings. At 34:11-35:44, Wiley explained that the Five created other gods as buffers for mortal devotion, avoiding the additional power and competition that directly receiving worship might create. Nothing before the Five is established by recorded history (03:00-03:40).
>
> **Reference:** [[Campaigns/Sands of Desolation/Player Knowledge & Theories/The Five Creators - Retrospective Working Notes|The Five Creators - Retrospective Working Notes]].

> [!warning]- Stage 2 — restricted supplemental evidence
> Emily identifies [[Intrix]] as the Archdevil of Guile and ruler of Hell, paired with [[Iferit]] in a purposeful balance. Intrix is described as the less-good counterpart, not a confirmed D&D alignment. Intrix and Iferit’s earlier fused-soul history is explicitly unknown to characters. See [[Reconstruction/Sands of Desolation/Sources/DM & Player Clarifications/2026-12-14 Supplemental Text Clarifications - Owner Relay|December 14 owner-relayed clarifications]] and the December 14 voice report. The two Chosen question remains unresolved.

**Status and scope (Stage 3):** Alive reflects the owner-approved continued-survival standard for an established Creator, not a new direct sighting. No unexplained location or alignment is assigned. Narci’s Session 52 testimony describes the greater forces and their Chosen; it does not establish that all gods, Chosen, vessels or patrons function identically.

Kona’s apparent Session 43 communication is not evidence of patronage or conversion; [[Bahamut]] is his established deity. Guile’s two reported Chosen remain unverified as individuals.

> [!warning]- Session 91 — Chosen succession (OOC)
> Emily believes selection criteria change each time. She refers to one of his current Chosen having challenged those who acted against her people, providing further evidence for multiple current Chosen, but exact identities, formal count and selection rules remain incompletely established. Do not assign a good/evil pair or change arch-being identities. Emily’s written input and Wiley’s supplemental conversation are player-level evidence, not general party knowledge.
>
> *Source: [[Reconstruction/Sands of Desolation/Live Session Records/Session 91 - Reconstruction Record|Session 91 reconstruction record]].*

> [!warning]- Session 91.5 — historical mantle and December 29 follow-up (restricted)
> [[Campaigns/Sands of Desolation/Session Journal/The Weight of a Mantle|The Weight of a Mantle (Session 91.5)]]: [[Worlds/Astodan/People/Zayn Elrash|Zayn]] names [[Worlds/Astodan/People/Skeletor|Skeletor]] as a historical Chosen of Guile; current possession, tenure, selection route, current count and identity with [[Worlds/Astodan/People/Karnet|Karnet]] are not established. Guile’s earlier multiple-Chosen evidence remains separate. His comment that Guile, [[Worlds/Astodan/People/Purity|Purity]] and [[Worlds/Astodan/People/Vigor|Vigor]] are relatively fortunate is testimony about the relative burden, not absence of any mantle effect. See [[Campaigns/Sands of Desolation/Player Knowledge & Theories/Karnet Is Skeletor Theory|Karnet Is Skeletor Theory]].
>
> *Sources: [[Campaigns/Sands of Desolation/Session Journal/The Weight of a Mantle|The Weight of a Mantle (Session 91.5)]]; [[Reconstruction/Sands of Desolation/Sources/DM & Player Clarifications/2026-12-29 - Emily Session 91.5 Follow-Up.txt|Emily’s December 29 follow-up]]; [[Campaigns/Sands of Desolation/Player Knowledge & Theories/The Five Creators - Retrospective Working Notes|The Five Creators – Retrospective Working Notes]].*
