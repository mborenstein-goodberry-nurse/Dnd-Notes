---
type: Creature
subtype: NPC
date: 11-18-2026
world: Astodan
campaigns:
- Sands of Desolation
status: Alive
statusAsOf: '[[Campaigns/Sands of Desolation/Session Journal/Lore Galore|Lore Galore]]'
attitude: Helpful
location: '[[Worlds/Astodan/Places/Gaia''s Cradle|Gaia''s Cradle]]'
home: null
origin: null
affiliations: []
relations:
- person: '[[Worlds/Astodan/People/Vigor|Vigor]]'
  type: Associated Creator
  certainty: DM confirmed (retrospective)
- person: '[[Worlds/Astodan/People/Narci|Narci]]'
  type: Ally; grants sight within the Bauble
  certainty: Confirmed (Session 52)
- person: '[[Worlds/Astodan/People/Bane|Bane]]'
  type: Fellow guardian of the great tree
  certainty: Confirmed (Session 52)
aliases: []
summary: Ancient Arch Elemental associated with Vigor; protects Gaia's Cradle and grants Narci sight within the
  Bauble.
portrait: null
tags: []
---
# Bastion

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

Bastion is an **Arch Elemental** associated with [[Worlds/Astodan/People/Vigor|Vigor]] in Astodan's divine hierarchy. Wiley confirmed this name during a recorded world-lore discussion on November 18, 2026. An earlier note also describes Bastion as an Arch Elemental but had not connected the name unambiguously to Vigor.

In Session 52, the party meets Bastion as an enormous, wood-like golem. He carries the party into the Bauble and communicates directly into their minds to avoid deafening them. He takes position near the great tree at Gaia's Cradle. Narci explains that he grants her sight while she is there.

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

There is no verified encounter with Bastion in reconstructed Sands of Desolation Sessions 0-21. A fellow player recalls an encounter with Vigor's elemental arch-being in a battle before "Skeletor" took an orb; which campaign and exact scene this refers to remain unverified.

- **[[Campaigns/Sands of Desolation/Session Journal/Lore Galore|Lore Galore]] (Session 52):** The party encounters Bastion in the Woods of Wonder and learns he is an ancient **Arch Elemental** (A12, 01:07:30-01:08:10). He transports them into the Bauble, grants Narci sight (01:10:30), explains its purpose is protection through mental speech (01:16:30-01:17:00), and takes position beside the great tree (01:17). The original journal explicitly associates him with Vigor, corroborating Wiley's retrospective identification.


- **[[Campaigns/Sands of Desolation/Session Journal/Lore Galore|Lore Galore]] (Session 52):** Narci identifies [[Worlds/Astodan/People/Bane|Bane]] as Bastion’s fellow guardian of the great tree. A12 01:51–01:52.

- **[[Campaigns/Sands of Desolation/Session Journal/The Battle Rages On|The Battle Rages On]] (Session 54):** Appears in [[Campaigns/Sands of Desolation/The Party/Weary|Weary]]'s uncertain Wild Magic vision: falls amid widespread devastation. This is a vision, not a witnessed event or evidence of a status or allegiance change. See [[Campaigns/Sands of Desolation/Mysteries/Weary's Vision of the Tree of Life|Weary's Vision of the Tree of Life]].

## Additional Details

**Confirmed:** Bastion = Vigor's Arch Elemental (DM Wiley, November 18, 2026, 08:39-08:50).

**Avoid a name collision:** [[Worlds/Astodan/Places/Hallowed Bastion|Hallowed Bastion]] is a separate place, not this arch-being.

**Unresolved:** Exact elemental composition, full powers, and the earlier battle scene. Appearance, protective role and location are now documented for Session 52.

> [!warning]- ✧ Out-of-Character Knowledge
> *Retrospective world lore and earlier-campaign testimony. Earlier retrospective evidence; see the Session 52 encounter above for subsequent discoveries.*
>
> **Name correction (DM Wiley, 08:39-08:50):** Vigor's arch-elemental is **Bastion**. The name **Solas** was intended for someone else. Do not describe Solas as Bastion or Vigor's arch-being.
>
> **Creation (DM Wiley, 05:51-06:45):** The Five made the arch-beings roughly 20-50 years after their own origin; each is the eldest of its kind. This gives Bastion a place in the pantheon; the Session 52 encounter is documented above.
>
> **Prior encounter (fellow-player account):** An elemental was encountered in a battle before "Skeletor" took an orb. Neither the event's date nor the party present is established in our current records.
>
> **Source:** [[Campaigns/Sands of Desolation/Other/Arch Demon Notes|Arch Demon Notes]]; [[Campaigns/Sands of Desolation/Player Knowledge & Theories/The Five Creators - Retrospective Working Notes|The Five Creators - Retrospective Working Notes]].
