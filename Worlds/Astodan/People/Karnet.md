---
type: Creature
subtype: NPC
date: 12-03-2026
world: Astodan
campaigns:
- Sands of Desolation
status: Alive
statusAsOf: '[[Campaigns/Sands of Desolation/Session Journal/Burn that shit|Burn that shit]]'
attitude: Unknown
location: '[[Worlds/Astodan/Places/Sirvanna|Sirvanna]]'
home: null
origin: null
affiliations:
- organization: '[[Worlds/Astodan/Organizations/Arcana Unleashed|Arcana Unleashed]]'
  role: Historical member
  status: Former
  certainty: Confirmed retrospective roster; group disbanded
relations:
- person: '[[Worlds/Astodan/People/Thrax|Thrax]]'
  type: Individual who reports Karnet as patron
  certainty: S37 reported patronage; exact class and arrangement unknown
aliases:
- Kharnet
summary: Historical Arcana Unleashed member, reported patron of Thrax, and inviter to the royal ball.
portrait: '[[z_Assets/Sands of Desolation/Karnet - Character Portrait.webp]]'
tags: []
---
# Karnet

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

A historical member of [[Worlds/Astodan/Organizations/Arcana Unleashed|Arcana Unleashed]] and a figure with access to the royal gathering in Sirvanna. The Session 37 account identifies Karnet as [[Worlds/Astodan/People/Thrax|Thrax]]’s patron, but the nature of that relationship, Karnet’s position and motives are not established. Karnet later personally invites the party to the royal ball.

*Player-supplied December 2026 character reference depicts blue-gray skin, dark hair and horns, green eyes, and purple-and-gold regalia. The artwork does not establish ancestry, equipment mechanics, time period or identity with Skeletor.*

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

- **[[Campaigns/Sands of Desolation/Session Journal/Duality of Mason|Duality of Mason]] (Session 37):** Named as Thrax’s patron while the party visits the smaller Mechanical Wonders workshop.

- **[[Campaigns/Sands of Desolation/Session Journal/Burn that shit|Burn that shit]] (Session 38):** Approaches the party as they travel toward Diane’s home and invites them to the main kingdom for a royal unveiling. The notes provisionally read the name of the unveiling as Beladramas and mention a Threeman performance; details are unresolved.

- **[[Campaigns/Sands of Desolation/Session Journal/Highlander Rules|Highlander Rules]] (Session 40):** The party recognizes Karnet in the [[Campaigns/Sands of Desolation/Other/Painting - Arcana Unleashed|Painting - Arcana Unleashed]] above the hearth at the ball. His presence in the painting is not evidence that he attended the ball.

## Additional Details

An invitation demonstrates access to the royal gathering but not personal attendance, political office or military authority. No direct later sighting displaces the S38 public checkpoint; the S86.5 vision remains private. Neither his reported tiefling ancestry nor shared historical affiliations establish the Skeletor theory.

> [!warning]- ✧ Out-of-Character Knowledge
> The December 1 conversation confirms the historical roster and spelling Karnet. His individual portrait was still unfinished. The nature of his patronage and the royal unveiling remain questions for the DM. Source: [[Reconstruction/Sands of Desolation/Batch Records/Batch 12 - Reconstruction Record#Source 05|Arcana Unleashed supplemental evidence]].

> [!warning]- Batch 22 player theory (OOC)
> Mason strongly suspects Karnet is Skeletor following Emily’s attempted explanation and Wiley’s smile. This is not established identity. See [[Campaigns/Sands of Desolation/Player Knowledge & Theories/Karnet Is Skeletor Theory|Karnet Is Skeletor Theory]].

> [!warning]- Private evidence — [[The Unforgetting]]
> Appears worn and unhappy during the procedure; no specific action or motive established. Reported vision from Soren’s perspective, not independently verified historical fact or party knowledge.

> [!warning]- Stage 2 — restricted supplemental evidence
> Emily’s May 13, 2026 description identifies Karnet as a tiefling, widely traveled and highly knowledgeable, and characterizes him as somewhat suspicious. This is retrospective player testimony, not evidence of allegiance or confirmation that Karnet is Skeletor. Her old group roster named Drax; Wiley’s later correction confirms Thrax.

> [!warning]- Session 91.5 — historical Chosen evidence (restricted)
> [[Campaigns/Sands of Desolation/Session Journal/The Weight of a Mantle|The Weight of a Mantle (Session 91.5)]]: [[Worlds/Astodan/People/Zayn Elrash|Zayn]]’s five historical Chosen overlap [[Worlds/Astodan/Organizations/Arcana Unleashed|Arcana Unleashed]]’s roster in four names, with [[Worlds/Astodan/People/Skeletor|Skeletor]] instead of Karnet. The discrepancy is additional circumstantial evidence for [[Campaigns/Sands of Desolation/Player Knowledge & Theories/Karnet Is Skeletor Theory|Karnet Is Skeletor Theory]], not a statement by Zayn that the two are the same or that Karnet held [[Worlds/Astodan/People/Guile|Guile]]. No merged identity, alias, present allegiance or new location.
>
> *Sources: [[Campaigns/Sands of Desolation/Session Journal/The Weight of a Mantle|The Weight of a Mantle (Session 91.5)]].*
