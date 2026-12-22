---
type: Creature
subtype: NPC
date: 11-05-2026
world: Astodan
campaigns:
- Sands of Desolation
status: Alive
statusAsOf: '[[Campaigns/Sands of Desolation/Session Journal/The Meetings Keep Dragon On|The Meetings Keep Dragon On]]'
attitude: Helpful
location: '[[Worlds/Astodan/Places/Helm|Helm]]'
home: '[[Worlds/Astodan/Places/Gavin’s Manor|Gavin’s Manor]]'
origin: null
affiliations: []
relations:
- person: '[[Campaigns/Sands of Desolation/The Party/Diane|Diane]]'
  type: Adoptive daughter
  certainty: Confirmed
- person: '[[Campaigns/Sands of Desolation/The Party/Weary|Weary]]'
  type: Son-in-law; initially wary, later trusted
  certainty: Confirmed marriage and established relationship
- person: '[[Worlds/Astodan/People/Apollo|Apollo]]'
  type: Deity of established religious devotion
  certainty: S45 shrines; exact role unconfirmed
aliases:
- Gavin
summary: Mayor of Helm, member of the theocracy’s council, Knight of Justice and Diane’s adoptive father.
portrait: null
tags: []
---

# Gavin Aceso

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

A human Knight of Justice and the adoptive father of [[Campaigns/Sands of Desolation/The Party/Diane|Diane]]. Stoic, bearded and physically powerful, he lives in [[Worlds/Astodan/Places/Gavin’s Manor|Gavin’s Manor]] in [[Worlds/Astodan/Places/Helm|Helm]], within [[Worlds/Astodan/Places/Sun Home|Sun Home]]. Initially wary of [[Campaigns/Sands of Desolation/The Party/Weary|Weary]], he eventually came to trust him, developing a familial bond with Diane’s husband. He rescued Diane when her mother [[Worlds/Astodan/People/Auriel Tabbris|Auriel Tabbris]] died during the dragon attack on Helm, and has devoted his life to protecting the city since then. He recalls losing friends in the attack. By the summit the city has improved defenses; his exact personal role in their design is not established.

Gavin used Modify Memory to seal Diane’s traumatic childhood memories and later repaired them with an unidentified spell. He recalls that her biological father was missing and that his name began with J. He supports Isabelle’s claim and welcomes the party to his home. Wiley confirms he is mayor of Helm and sits on the theocracy’s council. His Templars affiliation and participation in the second dragon attack remain unconfirmed.

*Sources: original character information sheet, p. 38; [[Campaigns/Sands of Desolation/Session Journal/Touching Kona's Wood|Touching Kona's Wood]]; [[Campaigns/Sands of Desolation/Session Journal/The Meetings Keep Dragon On|The Meetings Keep Dragon On]]. Meridian was the original background name for Helm (DM naming clarification).*

His mayoral office and council membership are distinct from the Knight of Justice title. He describes Helm’s walls, ballistae, additional paladins supplied by the Templars and the clerics’ protective Sanctuary aura; none establishes his personal design role, Templar membership or supreme authority over Sun Home. He recognizes Isabelle’s claim and hosts the gathering; his participation in the second dragon attack is unverified.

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

Before the original Astodan-series campaign, Gavin adopted and raised Diane. The adoption is from the player's retrospective account (2026-11-05); his description and residence are in the original notes (p. 38). He raised Diane following her mother’s death, before the events of Sands of Desolation.

- **[[Campaigns/Sands of Desolation/Session Journal/The Meetings Keep Dragon On|The Meetings Keep Dragon On]] (Session 45):** Reunites with Diane, recounts the dragon attack, identifies her missing biological father’s initial as J, and helps repair her memories. Joseph introduces himself at the summit; recognition is unverified.

- **[[Experimental Gloryholes]] (Session 90):** A hostile experiment mimics Gavin; this was not Gavin himself. Diane sends him a message after the encounter; response pending. No new evidence of Gavin’s actual condition or whereabouts.

## Additional Details


> [!warning]- ✧ Out-of-Character Knowledge
> *Player-only information. Record the source of each revelation and do not treat it as party knowledge.*

His last established living status is retained. The S90 imitation and unanswered Sending do not independently establish a change in his condition.
