---
type: Creature
subtype: NPC
date: 12-03-2026
world: Astodan
campaigns:
- Sands of Desolation
status: Missing
statusAsOf: null
attitude: Unknown
location: null
home: null
origin: null
affiliations:
- organization: '[[Arcana Unleashed]]'
  role: Historical core member
  status: Former
  certainty: Confirmed (retrospective OOC)
relations:
- person: '[[Campaigns/Sands of Desolation/The Party/Wynn|Wynn]]'
  type: Devotee; receives divine magic through Godric
  certainty: Wynn’s testimony S57
- person: '[[Queen Isabel]]'
  type: Great-great-granddaughter
  certainty: Confirmed by DM (December 2026)
aliases: []
summary: First king of the Griffin Empire, historical Arcana Unleashed member and Wynn’s patron; disappeared after the
  Equalizer War (retrospective lore).
portrait: '[[z_Assets/Sands of Desolation/Godric Griffith (Arcana Unleashed).png]]'
tags: []
---
# Godric Griffith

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

The first king of the [[Griffin Empire]] and historical member of [[Arcana Unleashed]], identified in the [[Painting - Arcana Unleashed|group portrait]]. [[Wynn]] names Godric as his patron in [[The Gay Clicker|Session 57]]. He is [[Queen Isabel]]’s great-great-grandfather, as confirmed by the DM following the family-tree discovery. His apparent ascension, current form, whereabouts and the means by which he acquired patron-level power are unknown.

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


- **[[Highlander Rules]] (Session 40):** Identified by Isabelle in the historical portrait; December 4–5 clarification corrects the erroneous Charles I entry.

- **[[The Gay Clicker]] (Session 57):** Wynn names Godric as the source of his divine magic. Identified as the Griffin Empire’s first king and historical Arcana Unleashed member. Wynn’s research including inquiries through the Templars of Fate and Arbiters of Reason yielded little success. Ascension mechanism and current form unknown.

- **[[Campaigns/Sands of Desolation/Session Journal/What Goes Up, Must Come Down|What Goes Up, Must Come Down]] (Session 70):** The family tree found by BearCrest and given to Diane establishes Queen Isabel’s lineage; Wiley later confirms that she is Godric’s great-great-granddaughter. Intermediate generations remain unidentified.

## Additional Details

> [!warning]- ✧ Arcana Unleashed — retrospective artwork and lore
> The historical portrait is assigned to Godric by elimination from the supplied set; the contributor confirms the roster, not the individual artwork assignment in words. The image shows a historical appearance, not necessarily his current form. Source: [[Reconstruction/Sands of Desolation/Batch Records/Batch 12 - Reconstruction Record#Source 05|Arcana Unleashed supplemental evidence]].

> The historical artwork is displayed in the overview.

> [!warning]- ✧ Batch 19 retrospective lore
> Mason reports Godric disappeared after the Equalizer War. Exact timing, fate and whereabouts are unknown. This does not imply death, contradict Wynn’s patron testimony, or establish when the adventurers learned the disappearance. The Session 63 journal’s ambiguous Griffin Empire reference likely concerns Godric but is not independently attributable in A24.

> [!warning]- Private evidence — [[The Unforgetting]]
> Kneels in prayer during the procedure; object and purpose of prayer unknown. Reported vision from Soren’s perspective, not independently verified historical fact or party knowledge.

Missing is an evidence-based exception to the continued-survival presumption: his disappearance after the Equalizer War is explicitly reported. No direct modern sighting, date of disappearance, physical location, ascension, lesser-deity status or Chosen designation is independently established. [[Godric Griffith's Ascension]] remains unresolved; Wynn’s patron testimony is not a physical sighting.

> [!warning]- Session 91.5 — historical Chosen evidence (restricted)
> [[Worlds/Astodan/People/Zayn Elrash|Zayn]] privately names Godric as a historical Chosen of Purity in [[Campaigns/Sands of Desolation/Session Journal/The Weight of a Mantle|The Weight of a Mantle (Session 91.5)]]. This is a meaningful prior designation, not independently verified contemporary mantle status, a physical sighting, confirmation of ascension or an explanation of [[Campaigns/Sands of Desolation/The Party/Wynn|Wynn]]’s patronage. Reconcile with the earlier Purity same-Chosen statement rather than assuming continued current service. See [[Worlds/Astodan/People/Purity|Purity]] and [[Campaigns/Sands of Desolation/Mysteries/Godric Griffith's Ascension|Godric Griffith’s Ascension]].
>
> *Sources: [[Campaigns/Sands of Desolation/Session Journal/The Weight of a Mantle|The Weight of a Mantle (Session 91.5)]].*
