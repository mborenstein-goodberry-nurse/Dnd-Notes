---
type: Creature
subtype: NPC
date: 11-05-2026
world: Astodan
status: Alive
attitude: Mixed
alignment: Unknown
aliases: []
tags: []
summary: Former overseer for Duke Ingrail, encountered alive in New Phyrexia and apparently connected with the Pirate King's court.
campaigns:
- Sands of Desolation
statusAsOf: '[[Campaigns/Sands of Desolation/Session Journal/The Session of Surge|The Session of Surge]]'
location: '[[Worlds/Astodan/Places/New Phyrexia]]'
home: null
origin: null
affiliations: []
relations:
- person: '[[Worlds/Astodan/People/Duke Ingrail|Duke Ingrail]]'
  type: Former employer and superior
  certainty: Confirmed S2.5–3
- person: '[[Worlds/Astodan/People/Graves Hellborne|Graves Hellborne]]'
  type: Claimed employer / sender of emissary
  certainty: Joey’s claim S15; office unknown
portrait: null
---

# Joey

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

A large, gruff guard and overseer working within [[Duke Ingrail]]'s slave operation. He supervised prisoners, their work details, and preparations for the Blood Games. His ancestry remains unestablished, and his movements between the Blood Games and his confirmed reappearance in Session 15 are undocumented.

**[[Campaigns/Sands of Desolation/Session Journal/The Session of Surge|Session 15]]:** Joey is encountered again at a tavern in [[Worlds/Astodan/Places/New Phyrexia|New Phyrexia]]. He is alive and presents himself as an emissary sent by [[Worlds/Astodan/People/Graves Hellborne|Graves Hellborne]] to find the company, though his exact office or allegiance is not established. He behaves sociably despite the party's difficult history with him. His arms are bandaged and scarred. [[Campaigns/Sands of Desolation/The Party/Amorpha|Amorpha]] steals the **Brutalizers necklace** he wears; wearing its emblem is not enough to establish formal guild membership. His prior role under Duke Ingrail remains part of his history.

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
- **Session 2.5 — [[Prison Scheming]]:** Visited the imprisoned [[Diane]] and [[Weary]] with his subordinate **Billy**. He berated Diane for marrying a tiefling and warned that the captives would soon fight for their lives.
- **Session 3 — [[Happy Hunger Games!]]:** Oversaw forced labor, physical conditioning and the prisoners' movement toward the arena. He described the coming contest and the incentives captives might earn, while emphasizing their lack of freedom. During the arena proceedings he was present in an overseeing role. The exact scope of his authority outside Ingrail's operation is unknown.
- **[[Campaigns/Sands of Desolation/Session Journal/The Session of Surge|Session 15]]:** Reappears in New Phyrexia, claims Graves Hellborne sent him, and escorts the companions to the Pirate King's court. Amorpha takes his Brutalizers necklace. The precise duties he now performs are unknown.

## Additional Details

The bandages and scars observed in New Phyrexia are not evidence of how he was injured. His earlier role under Ingrail and reported service to Graves are separate historical associations; no Brutalizers membership or current formal office established.

**Associated historical thread:** Joey worked with Billy. The private identity resolution is preserved in [[Who Is Billy]]; Joey’s knowledge of that identity is not established.

**Source:** Original Session 2.5 journal/Google Docs and Session 3 recordings B02/B03.


> [!warning]- ✧ Out-of-Character Knowledge
> *Player-only information. Record the source of each revelation and do not treat it as party knowledge.*
