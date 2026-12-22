---
type: Creature
date: 04-03-2026
world: Astodan
status: Alive
summary: Red Bishop and Grand Arbiter who served Biara, questioned his faith and assisted in Queen Isabel’s rescue.
attitude: Mixed
alignment: Unknown
aliases:
- Alaric the Red Bishop
tags:
- NPC
campaigns:
- Sands of Desolation
subtype: NPC
statusAsOf: '[[What Goes Up, Must Come Down]]'
location: '[[Isabel''s Castle]]'
home: null
origin: null
affiliations:
- organization: '[[Red Church]]'
  status: Unknown
  certainty: Confirmed historical office; post-Session 70 standing unknown
  role: Red Bishop
- organization: '[[Grand Arbiters]]'
  status: Unknown
  certainty: Confirmed historical office; post-Session 70 standing unknown
  role: Grand Arbiter; reportedly bolsters troops
relations:
- person: '[[Worlds/Astodan/People/Queen Isabel|Queen Isabel]]'
  type: Sovereign whose rescue he assisted
  certainty: Confirmed (Session 70)
- person: '[[Worlds/Astodan/People/Biara|Biara]]'
  type: Red Queen figurehead he served
  certainty: Confirmed (Session 68); degree of knowing complicity unresolved
- person: '[[Worlds/Astodan/People/Sir Alabaster|Sir Alabaster]]'
  type: Priest reportedly imprisoned by Alaric
  certainty: Zonk testimony (Session 59)
portrait: '[[Alarac the Red Bishop.jpg]]'
---
# Alaric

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

Alaric, the **Red Bishop**, is a priest of the [[Griffin Empire]] and a leading figure in the [[Red Church]]. [[Garth]] describes him as cruel; [[Zonk]] reports that he imprisoned [[Sir Alabaster]]. He demands an offering of servitude before the party can meet the Red Queen, accepts [[Jimminey]]’s signature alone, and presents the contract to [[Biara]]. Under truesight he appears human; the contract appears to him to be in Common according to the DM. When Biara’s illusion drops, he collapses clutching his head. The extent of his understanding, control or complicity remains unresolved. After Biara’s defeat, he weeps, believes the queen is still alive, and assists in finding and freeing her. His ultimate allegiance and office standing are not established. The [[Omnomicon]] identifies him as a pre-existing [[Grand Arbiters|Grand Arbiter]] and priest whose influence grew with the leadership change; it associates him with bolstering troops.

Both historical offices are confirmed; his current membership and standing after Biara’s overthrow are unknown, not proof of resignation or dismissal. His collapse, later attack and assistance support retaining a Mixed attitude.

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

- **[[All the Homies love Garth the Guild Guard]] (Session 58):** [[Garth]] warns the party to avoid the Red Bishop, describing him as cruel.
- **[[Diamonds are a Girl's Best Friend]] (Session 59):** [[Zonk]] reports that Alaric imprisoned [[Sir Alabaster]]. No direct confirmation of the imprisonment or later revelations.

- **[[Hit the Ground Running]] (Session 68):** Demands a contract, escorts the group to [[Biara]], and collapses when she is exposed; death is not established.

- **[[Omnomicon Question Session]] (Session 68.5):** [[Omnomicon]] reports prior [[Grand Arbiters|Grand Arbiter]] status and increased religious influence after the change of leadership.

- **[[Corrupted Castle Calamity]] (Session 69):** Shaken by Biara’s revelation; BearCrest and Veldrin urge him to protect his people. His Guiding Bolt misses BearCrest; he then casts Sanctuary.

- **[[What Goes Up, Must Come Down]] (Session 70):** Weeps after Biara’s defeat, lends his necklace gifted by the queen for the search, and lights one magical brazier with Guiding Bolt; Phoebe lights both. Assists in her rescue.

## Additional Details


> [!warning]- ✧ Out-of-Character Knowledge
> *Player-only information. Record the source of each revelation and do not treat it as party knowledge.*
>
> Wiley confirms the spelling Alaric and that the Red Bishop was **not** the person associated with the rumors in Session 52. At that time he followed the Red Queen, regarded the rumors as heresy, and was turning the queen into a religious figurehead. The party’s knowledge of this role at the [[Lore Galore|Session 52]] checkpoint is not established. [[2026-12-08 Batch 15 Supplemental Clarifications|December 8 supplemental clarifications]].

> [!note]- Legacy alignment (OOC)
> Prior recorded alignment: **Unaligned**. Independent confirmation was not located in the in-scope evidence review; current alignment metadata is Unknown. The prior value is retained here for provenance, not established canon.
