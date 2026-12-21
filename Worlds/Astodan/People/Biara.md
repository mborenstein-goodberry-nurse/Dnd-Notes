---
type: Creature
date: 04-17-2026
world: Astodan
status: Dead
summary: Greater succubus exposed as Queen Isabel’s impostor; defeated in the castle and dissolved into fire and ash.
attitude: Hostile
alignment: Unknown
aliases:
- Red Queen
tags: []
campaigns:
- Sands of Desolation
subtype: NPC
statusAsOf: '[[What Goes Up, Must Come Down]]'
location: '[[Isabel''s Castle]]'
home: null
origin: null
affiliations:
- organization: '[[Worlds/Astodan/Organizations/Red Church|Red Church]]'
  role: Historical figurehead
  status: Former
  certainty: Confirmed during impersonation; defeated S70
relations:
- person: '[[Worlds/Astodan/People/Queen Isabel|Queen Isabel]]'
  type: Monarch whose identity and authority Biara usurped
  certainty: Confirmed (Sessions 68–70)
- person: '[[Worlds/Astodan/People/Alaric|Alaric]]'
  type: Red Bishop who served the Red Queen; later aided Isabel’s rescue
  certainty: Confirmed; knowing complicity unestablished
- person: '[[Campaigns/Sands of Desolation/The Party/Jimminey|Jimminey]]'
  type: Signatory whose contract of servitude Biara holds
  certainty: Confirmed (Session 68)
- person: '[[Worlds/Astodan/People/Pleasure|Pleasure]]'
  type: Reported source of the manticores associated with Biara
  certainty: Queen Isabel’s testimony (Session 70)
portrait: '[[The_Red_Queen.jpg]]'
---
# Biara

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

A greater succubus who assumed the appearance and authority of [[Queen Isabel]] in the [[Griffin Empire]]. Known as the Red Queen, she receives visitors in [[Isabel's Castle]] and is the focus of the [[Red Church]]’s gospel. Her apparent form is a pale brunette monarch; truesight reveals a horned, red-skinned devil. [[Jimminey]] signs a contract of servitude presented by [[Alaric]]; Biara holds it. She is immune to fire in the encounter recorded in Session 68. Her exact date of replacement and full extent of influence remain unknown. She is defeated in Session 70; whether this constitutes permanent planar death is unknown. The genuine queen is recovered alive.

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

- **[[It Begins...|Session 1]] — before the impersonation:** [[Queen Isabel]] assigned the party its mission at [[Isabel's Castle]]. Biara was not identified or implicated in that meeting.
- **Before [[Hit the Ground Running|Session 68]]:** Player recollection places the impersonation after the original mission assignment; the exact beginning is unknown.

- **[[Hit the Ground Running]] (Session 68):** [[Weary]] and [[Veldrin]] see through the disguise; [[Jimminey]]’s [[Heat Metal]] exposes Biara to the assembled party. Eight [[Vindicators]] transform and two [[Erinyes]] descend. The player confirms her name and greater succubus identity were learned at the reveal.

- **[[Corrupted Castle Calamity]] (Session 69):** Uses Chainshot, charm and lair actions; **AC 23** observed, radiant and necrotic damage reduced, and fire immunity established earlier. Exact resistance multipliers and charm DC unknown.

- **[[What Goes Up, Must Come Down]] (Session 70):** Her kiss damages Isabelle and reduces her maximum hit points; she heals. Veldrin’s **166 damage** sequence defeats her, she evaporates into fire and ash, her charm ends and remaining corrupted paladins burn. Jimminey is banished. The broken-heart locket is recovered.

- **[[Campaigns/Sands of Desolation/Session Journal/What Goes Up, Must Come Down|What Goes Up, Must Come Down]] (Session 70 — subsequent audience):** Queen Isabel reports that Rose was present and provided Biara with manticores. This is the queen’s account, not a new direct sighting of Pleasure. Alaric helps rescue the true queen; his earlier service does not establish knowing complicity.

## Additional Details

The Red Church’s surviving membership and leadership are unknown. Biara’s defeat is established as of Session 70; permanent destruction on her native plane is not established. The broken-heart locket is distinct from the infernal contract; its meaning remains unresolved.


> [!warning]- ✧ Out-of-Character Knowledge
> *Player-only information. Record the source of each revelation and do not treat it as party knowledge.*

> [!note]- Legacy alignment (OOC)
> Prior recorded alignment: **Lawful Evil**. Independent confirmation was not located in the in-scope evidence review; current alignment metadata is Unknown. The prior value is retained here for provenance, not established canon.
