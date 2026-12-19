---
type: Creature
subtype: NPC
date: 04-21-2026
world: Astodan
status: Alive
summary: Pirate King of New Phyrexia; reportedly raised Damien, extracted and killed Arthur in Session 46, and departed
  with the twin-headed dragon.
attitude: Hostile
alignment: Unaligned
aliases:
- Pirate King
tags: []
campaigns:
- Sands of Desolation
statusAsOf: '[[Campaigns/Sands of Desolation/Session Journal/Perserverance|Perserverance]]'
location: '[[Worlds/Astodan/Places/Helm|Helm]]'
home: null
origin: null
affiliations:
- organization: '[[Worlds/Astodan/Organizations/Arcana Unleashed]]'
  role: Historical member
  status: Unknown (present day)
  certainty: Confirmed (retrospective OOC)
relations:
- person: '[[Campaigns/Sands of Desolation/Other/Damien Castellanos|Damien Castellanos]]'
  type: Reported upbringing of Damien
  certainty: Historical character account; unverified
portrait: '[[z_Assets/Sands of Desolation/Graves Hellborne (Arcana Unleashed).png]]'
---

# Graves Hellborne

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
> *Historical portrait — Arcana Unleashed era; not a verified current appearance.*
>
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

**Graves Hellborne** is the **Pirate King** of [[Worlds/Astodan/Places/New Phyrexia|New Phyrexia]]. The company meets his court in [[Campaigns/Sands of Desolation/Session Journal/Blueberry Weary|Session 14]] and returns in [[Campaigns/Sands of Desolation/Session Journal/The Session of Surge|Session 15]]. He is associated with five guilds: **Sewer Rats, Flesh Takers, Extortionists, Brutalizers,** and [[Worlds/Astodan/Organizations/Phantom Blades|Phantom Blades]]. His precise arrangement with each guild remains unknown. His schnauzer is named **Spore**.

[[Campaigns/Sands of Desolation/The Party/Amorpha|Amorpha]] recognizes Graves as the scarred, pirate-like figure from her earlier dreams; his reason for appearing to her remains unexplained. He also discusses private business with [[Campaigns/Sands of Desolation/The Party/Grayson|Grayson]] in Session 15. Arthur seems familiar with him in Session 14, but any deeper alliance is unconfirmed.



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

- **[[Campaigns/Sands of Desolation/Session Journal/Blueberry Weary|Session 14]]:** The company reaches his kingdom, learns of the five guilds, and encounters his court; **Damascus** is reported as the Phantom Blades' leader (spelling provisional).
- **[[Campaigns/Sands of Desolation/Session Journal/The Session of Surge|Session 15]]:** Speaks to Grayson about undisclosed business; Grayson then leaves by magic with Creed. Graves identifies or confirms the name of his dog, Spore, and estimates a stolen Brutalizers necklace at 50–100 gp. Amorpha directly recognizes him as her dream visitor.

- **[[Campaigns/Sands of Desolation/Session Journal/A Nice Chat with the Pirate King|A Nice Chat with the Pirate King]] — Weary’s private audience:** [[Campaigns/Sands of Desolation/Session Journal/A Nice Chat with the Pirate King|A Nice Chat with the Pirate King]] records Graves recognizing Weary’s long-standing curse and describing the Necrotic Spires as the result of a warlock’s use of an **uncorrupted living soul**, which Graves said could no longer be undone. He also reported worsening seas, nocturnal undead, golems gathering bodies, and action by the Dominion and Sirvanna. These are **Graves’s claims**, not independently verified explanations. Weary, using Truesight, recognized Graves’s hidden apparatus as life support; Graves did not say so, and no purpose beyond that observed function is established.
- **[[Campaigns/Sands of Desolation/Session Journal/A Deal Broken|A Deal Broken]]:** Asked the company to leave his meeting room to make way for [[Worlds/Astodan/People/Pleasure]], with whom he reportedly had prior arrangements. Separate written sources report that Grayson **won his freedom** from Graves in a dice contest; the terms and exact chronology are not established.

- **[[Campaigns/Sands of Desolation/Session Journal/Highlander Rules|Highlander Rules]] (Session 40):** Identified in the historical [[Campaigns/Sands of Desolation/Other/Painting - Arcana Unleashed|portrait]] at the royal ball; not physically present.

- **[[Campaigns/Sands of Desolation/Session Journal/We Forget Consent|We Forget Consent]] (Session 43):** Damien recounts being raised by Graves after enslavement; Graves is believed responsible for mind-control programming.

- **[[Campaigns/Sands of Desolation/Session Journal/The Meetings Keep Dragon On|The Meetings Keep Dragon On]] (Session 45):** Attends the summit physically while concealing himself among the crowd; privately beckons Damien.

- **[[Campaigns/Sands of Desolation/Session Journal/Perserverance|Perserverance]] (Session 46):** Demands his son back, calls Arthur something resembling a virus, and shoots off the shared body’s leg and extracts Arthur with a device driven into its chest, killing Arthur as an individual. Temporarily paralyzed at an uncertain point, he departs with the twin-headed dragon. Last observed at Helm; destination unknown.


- **[[Campaigns/Sands of Desolation/Session Journal/Lore Galore|Lore Galore]] (Session 52):** Narci recognizes the Pirate King’s name as Graves Hellborne when asked about him and the two-headed dragon (A12 01:56–01:57). She offers no confirmed motive or whereabouts.

## Additional Details


> [!warning]- ✧ Out-of-Character Knowledge
> *Player-only information. Record the source of each revelation and do not treat it as party knowledge.*

> [!warning]- ✧ Private observation — Session 15
> A temporary 60-foot [[The Wanderer's Guide to the Multiverse/Dictionary/Truesight|Truesight]] effect allows [[Campaigns/Sands of Desolation/The Party/Weary|Weary]] to see beyond Graves' outward illusion: scars, tubing containing reddish liquid, mechanical apparatus, and concealed weapons. Graves notices the reaction and gives a subtle acknowledgment. **Only Weary is confirmed to have seen these details; the apparatus' purpose is unknown.**

> [!warning]- ✧ Arcana Unleashed — retrospective artwork and lore
> The Pirate King is named in the Session 40 portrait. Later OOC dialogue describes an illusion concealing his cybernetic appearance; extent and timing of changes remain uncertain. Earlier private observations remain separately sourced.
> Source: [[Reconstruction/Sands of Desolation/Batch Records/Batch 12 - Reconstruction Record#Source 05|supplemental evidence]].
>
> The historical artwork is displayed in the overview.
>
> **Later cybernetic appearance (OOC)**
> ![[z_Assets/Sands of Desolation/Graves Hellborne (Cybernetic Form).png|240]]

> [!note]- Private character knowledge / reconstruction context
> [[A Voice in the Void]] (80.5): Arthur hears Graves worry about his boys and insist on seeing his son. Graves later apologizes to Arthur for forcibly separating him from Damien and Soren. The exact timing and relationship details remain unestablished; this does not establish a new public attitude or parentage.

> [!warning]- Private family and procedure evidence (The Unforgetting)
> Emily reports that Damien’s earlier Omnomicon inquiry names two deceased wives: [[Sanica Priest]], who reportedly died without children, and [[Evangeline Tempest]], who reportedly had a son and daughter and died of an unknown disease. These are reported research findings, not general party knowledge. In Soren’s visions Graves comforts a stricken youth, argues with Zayn, pulls a lever during a soul-transfer procedure, receives an angry reaction from the mother, and later grieves after her departure. Exact identities, chronology and purpose remain unknown. See [[Graves Wives Shared Identity Theory]] and [[Trio Origin Theory]].

> [!warning]- Session 91 — Chosen identity and protection (OOC)
> Wiley confirms Graves is Hostility’s Chosen and his historical membership in [[Arcana Unleashed]] affords protection. Emily confirms the current Chosen must be defeated in a prescribed one-on-one fight to the death by any successor. No direct confrontation, new Graves sighting, or change to present-day Arcana Unleashed membership is established.
>
> *Source: [[Reconstruction/Sands of Desolation/Live Session Records/Session 91 - Reconstruction Record|Session 91 reconstruction record]].*
