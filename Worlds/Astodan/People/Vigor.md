---
type: Creature
subtype: NPC
date: 11-18-2026
world: Astodan
campaigns:
- Sands of Desolation
status: Alive
statusAsOf: '[[Campaigns/Sands of Desolation/Session Journal/A Whole Thang|A Whole Thang]]'
attitude: Helpful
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
- person: '[[Worlds/Astodan/People/Hostility|Hostility]]'
  type: Fellow Creator
  certainty: Confirmed (retrospective cosmology)
- person: '[[Worlds/Astodan/People/Purity|Purity]]'
  type: Fellow Creator
  certainty: Confirmed (retrospective cosmology)
- person: '[[Worlds/Astodan/People/Bastion|Bastion]]'
  type: Associated arch-being
  certainty: DM confirmed (retrospective)
- person: '[[Worlds/Astodan/People/Narci|Narci]]'
  type: Patron of former Chosen Narci
  certainty: S52 historical role; death and succession DM-confirmed Dec 24 (OOC)
- person: '[[Worlds/Astodan/People/Warrick|Warrick]]'
  type: Current Chosen (OOC)
  certainty: Wiley confirmed Dec 24; exact date and method unknown
- person: '[[Campaigns/Sands of Desolation/The Party/Noisy Owlbear|Noisy Owlbear]]'
  type: Recipient of reported blessing and guidance
  certainty: Sessions 32 and 34; not a Chosen appointment
aliases: []
summary: 'One of the Five Creators; associated with Bastion. Narci was his Chosen; Warrick now holds the title (DM confirmation OOC December 24).'
portrait: null
tags: []
---
# Vigor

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

Vigor is the **divine figure Narci invoked as her patron** during the party's Session 19 visit to her grove. She described herself as his faithful servant and said she needed to consult him before providing certain further assistance. **Vigor did not appear or speak to the party** in the surviving Session 19–21 evidence.

Through Session 21 no direct appearance was established. In Session 32, he appeared to Owlbear in green armor and a bull helm. His wider place among the Five and Narci's Chosen role become shared knowledge in Session 52. Earlier retrospective details remain separated below.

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

- **[[Campaigns/Sands of Desolation/Session Journal/Travel & Lore for Weary|Travel & Lore for Weary]] (Session 19 — mentioned, not encountered):** [[Worlds/Astodan/People/Narci|Narci]] identified herself as Vigor's faithful servant and said she would consult him about further help for the travelers. The party received guidance from Narci, **not a direct audience with Vigor**. No direct contact with him is established through Session 21.

- **[[Campaigns/Sands of Desolation/Session Journal/A Rest Before Battle|A Rest Before Battle]] (Session 32):** Appeared to Owlbear in green armor and a bull helm. The Blessing of Heroism was associated with his appearance; its mechanics are not recalled.

- **[[Campaigns/Sands of Desolation/Session Journal/A Whole Thang|A Whole Thang]] (Session 34):** Appears following Owlbear’s symbolic burial; tells him to follow his heart. A bear god is mentioned, but the precise exchange remains unclear.

- **[[Campaigns/Sands of Desolation/Session Journal/Lore Galore|Lore Galore]] (Session 52):** At [[Worlds/Astodan/People/Narci|Narci]]'s retreat in the Bauble, the party learns that Vigor is an ancient force with a vessel; if discorporated, he survives as a force until a new vessel is created (A12, 01:18:10-01:18:55). Narci identifies herself as a Chosen (01:31:50-01:33:35), corroborating her established service to Vigor. She believes the current sickness is linked to something attempting to ascend to his power (01:20:19-01:20:30). Vigor does not appear personally in this encounter.

## Additional Details

**Historical knowledge boundary:** Through Session 21, the party knows Vigor by name because [[Worlds/Astodan/People/Narci|Narci]] declared herself his servant in Session 19. There is **no direct appearance** or evidence that the party understood Vigor's wider status.

**DM source:** Interview with Wiley while playing PEAK, November 18, 2026. The interview remains the source for details not independently learned in Session 52.

**Session 52 knowledge:** Narci describes each of the greater forces as having an associated greater entity and Chosen. The forces cannot ordinarily intervene unless the fabric of existence is severely threatened (A12, 01:32-01:35). The specific earlier-campaign associations and creation chronology below retain their original retrospective provenance.

> [!warning]- ✧ Out-of-Character Knowledge
> *Retrospective setting knowledge, not established to the Sands party through Session 21.*
>
> **Creator deity:** Vigor is one of the Five ([[Worlds/Astodan/People/Guile|Guile]], [[Worlds/Astodan/People/Dread|Dread]], [[Worlds/Astodan/People/Hostility|Hostility]], [[Worlds/Astodan/People/Vigor|Vigor]], and [[Worlds/Astodan/People/Purity|Purity]]). Wiley confirmed that these gods embody concepts connected to their names, rather than fixed moral alignment categories (04:01-04:45). Vigor is male by corrected player testimony; no physical form was recorded in that interview; the Session 32 appearance is documented above. A full domain explanation is not established.
>
> **Chosen:** [[Worlds/Astodan/People/Narci|Narci]], the blind female monk and shaman encountered in Session 19, is **Vigor's Chosen**, confirmed by the player after checking earlier-campaign knowledge. This identity was not established in-character in Session 19; it is corroborated in Session 52.
>
> **Arch-being: [[Worlds/Astodan/People/Bastion|Bastion]], Arch Elemental.** Wiley confirmed this at **08:39-08:50** of the November 18 recording. **Solas was a proposed name for someone else**, not Vigor's arch-being. The S52 encounter and S57 orb theft are now documented; an earlier-campaign recollection remains unplaced.
>
> **Category history:** Wiley says the Five created the arch-beings roughly **20-50 years** after their own origins; the arch-beings are the eldest of their respective types. Chosen came later from sentient beings (05:51-06:45). The Five created lesser gods to receive mortal worship on their behalf, avoiding the extra power and competition direct devotion might cause (34:11-35:44).
>
> **Source register:** [[Campaigns/Sands of Desolation/Player Knowledge & Theories/The Five Creators - Retrospective Working Notes|The Five Creators - Retrospective Working Notes]].

**Status and scope (Stage 3):** Alive reflects the owner-approved continued-survival standard for an established Creator, not a new direct sighting. No unexplained location or alignment is assigned. Narci’s Session 52 testimony describes the greater forces and their Chosen; it does not establish that all gods, Chosen, vessels or patrons function identically.

Narci’s proposed succession by [[Warrick]] in Session 57 is not a completed transfer. Vigor’s vessel survival is Narci’s description of Vigor, not evidence for all deities. Owlbear’s blessing and symbolic burial do not establish appointment as Chosen. The unclear bear-god mention is retained as evidence rather than a separate profile.

> [!warning]- Session 91 — Chosen succession (OOC)
> Emily explains mentor-to-mentee succession: the mentor trains a successor, and a nonlethal duel in which the mentee defeats their mentor establishes readiness. [[Narci]]’s prior intent to pass her mantle to [[Warrick]] is corroborated as a plausible application; no completed succession established. Emily’s written input and Wiley’s supplemental conversation are player-level evidence, not general party knowledge.
>
> *Source: [[Reconstruction/Sands of Desolation/Live Session Records/Session 91 - Reconstruction Record|Session 91 reconstruction record]].*

> [!warning]- December 24 — succession confirmed (OOC)
> Wiley confirms [[Narci]] has died and [[Warrick]] now holds Chosen of Vigor. Historical S52/S57 records and S91 general succession explanation remain correct at their checkpoints. No evidence establishes a mentor/mentee duel occurred in Warrick’s case, the exact timing or what powers changed hands. [[Reconstruction/Sands of Desolation/Sources/DM & Player Clarifications/2026-12-27 - Post-Review Owner Relay|December 27 owner-relayed clarifications]].

> [!warning]- Session 91.5 — historical mantle and December 29 follow-up (restricted)
> [[Campaigns/Sands of Desolation/Session Journal/The Weight of a Mantle|The Weight of a Mantle (Session 91.5)]]: [[Worlds/Astodan/People/Zayn Elrash|Zayn]] names [[Worlds/Astodan/People/Thrax|Thrax]] as a historical Chosen of Vigor and describes Vigor as relatively fortunate compared with [[Worlds/Astodan/People/Dread|Dread]] and [[Worlds/Astodan/People/Hostility|Hostility]]. This private testimony does not establish the dates/sequence from Thrax to [[Worlds/Astodan/People/Narci|Narci]], [[Worlds/Astodan/People/Drax|Drax]]’s role, or a particular transfer. Wiley’s separate December 24 confirmation that Narci died and [[Worlds/Astodan/People/Warrick|Warrick]] now holds Vigor remains controlling. Emily’s later clarification about mantle-specific relinquishment and reversibility does not establish a completed duel or a universal term limit.
>
> *Sources: [[Campaigns/Sands of Desolation/Session Journal/The Weight of a Mantle|The Weight of a Mantle (Session 91.5)]]; [[Reconstruction/Sands of Desolation/Sources/DM & Player Clarifications/2026-12-29 - Emily Session 91.5 Follow-Up.txt|Emily’s December 29 follow-up]]; [[Campaigns/Sands of Desolation/Player Knowledge & Theories/The Five Creators - Retrospective Working Notes|The Five Creators – Retrospective Working Notes]].*
