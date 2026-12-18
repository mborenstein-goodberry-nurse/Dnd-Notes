---
type: Creature
subtype: NPC
date: 04-23-2026
world: Astodan
status: Dead
attitude: Hostile
summary: Slaveholding duke and merchant who betrayed the company and forced them into the Blood Games; killed by Session 4.
alignment: Unknown
aliases:
- Duke
tags: []
campaigns:
- Sands of Desolation
statusAsOf: '[[Happy Hunger Games!]]'
location: '[[Worlds/Astodan/Places/Ingrail''s Estate|Ingrail''s Estate]]'
home: '[[Ingrail''s Estate]]'
origin: null
affiliations: []
relations:
- person: '[[Worlds/Astodan/People/Joey|Joey]]'
  type: Former subordinate overseer
  certainty: Confirmed S2.5–3
- person: '[[Worlds/Astodan/People/Pleasure|Pleasure]]'
  type: Superior to whom Ingrail visibly deferred
  certainty: Observed S3; title and exact arrangement unknown
- person: '[[Worlds/Astodan/People/Xerac|Xerac]]'
  type: Lich who reported Ingrail supplied him with corpses
  certainty: Xerac’s testimony S4
portrait: null
---
# Duke Ingrail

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

A tea-and-coffee merchant and duke in the [[Grand Exchange]], Ingrail operated a slaveholding estate where enchanted collars and suppressing restraints were used to control captives. His hospitality was a deception: the adventurers were poisoned, imprisoned and forced into labor and the Blood Games. The rose-masked woman exercised authority over him, but their exact political arrangement is unknown. His death is confirmed in the Session 4 aftermath, with the precise circumstances unverified.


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

- **Session 2:** Approached the party as a tea-and-coffee merchant in the [[Grand Exchange]], offered dinner and lodging, and presented his enchanted-collar-wearing servants as happy. He later used poison and suppressing restraints in an attempted enslavement; the next session confirms his success.
- **Session 2.5:** The party was imprisoned beneath his estate, where guards spoke of a coming arena fight.
- **Session 3 / confirmed by the start of Session 4:** Presided over forced labor and the Blood Games; appeared deferential and afraid before the powerful rose-masked woman. **Ingrail was killed**, as confirmed by the player during the Batch 2 worldbuilding review; Mason’s Pass 7 clarification identifies the killer as the shared body in the Billy disguise. The available recordings do not establish the precise moment or method of his death. His last documented personal appearance remains in Session 3.
- **Session 4 — aftermath:** Xerac describes Ingrail as a source of corpses. The report establishes Xerac’s claim, not the details of the arrangement.



## Additional Details


> [!warning]- ✧ Out-of-Character Knowledge
> *Player-only information. Record the source of each revelation and do not treat it as party knowledge.*

> [!warning]- Stage 2 — restricted supplemental evidence
> Emily’s October 1, 2024 hint, in response to discussion of whether Ingrail took orders from Elrash, says the relevant man was a friend of Elrash, not under him, and asks where Elrash originally came from. The original image and antecedent are missing; do not establish the exact relationship, overwrite the party’s historical impressions or create an employer hierarchy.

> [!warning]- Restricted character knowledge / retrospective evidence
> Arthur privately disclosed the shared body’s guard disguise Billy to Thornwick, corroborated by Mason’s recollection. Mason now confirms the killer was Billy; Damien is suspected to have controlled the body at the time but is not confirmed. Billy was a disguise, not a separate person. See [[Shared Body]] and [[Who Is Billy]]; do not backdate party-wide knowledge.

> [!note]- Legacy alignment (OOC)
> Prior recorded alignment: **Unaligned**. Independent confirmation was not located in the in-scope evidence review; current alignment metadata is Unknown. The prior value is retained here for provenance, not established canon.
