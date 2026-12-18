---
type: Creature
date: 04-17-2026
world: Astodan
status: Alive
summary: Restored monarch of the Griffin Empire, freed from Biara’s imprisonment; promises imperial support.
attitude: Helpful
alignment: Unknown
aliases:
- Isabel
- Isabel Griffin
tags: []
campaigns:
- Sands of Desolation
subtype: NPC
statusAsOf: '[[Campaigns/Sands of Desolation/Session Journal/Old Friends, New Allies|Session 79]]'
location: '[[Worlds/Astodan/Places/Griffin Home|Griffin Home]]'
home: null
origin: null
affiliations: []
relations:
- person: '[[Godric Griffith]]'
  type: Great-great-grandfather
  certainty: Confirmed by DM (December 2026)
- person: '[[Worlds/Astodan/People/Sir Alabaster|Sir Alabaster]]'
  type: Reported personal aide and priest
  certainty: Zonk testimony (Session 59)
- person: '[[Worlds/Astodan/People/Alaric|Alaric]]'
  type: Imperial priest who assisted her rescue
  certainty: Confirmed (Session 70)
- person: '[[Worlds/Astodan/People/Biara|Biara]]'
  type: Impostor who usurped her position
  certainty: Confirmed (Sessions 68–70)
portrait: null
---
# Queen Isabel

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

The reigning monarch of the [[Griffin Empire]] (restored in Session 70; [[Godric Griffith]] was its first king) and the adventurers’ patron, who commissioned their mission to reclaim [[The Wastes]]. The empire was known for inclusion and opposition to slavery. Reports from [[Garth]] and [[Zonk]] later described altered policies, the rise of the [[Red Church]], and the reported imprisonment of her aide [[Sir Alabaster]]. In [[Hit the Ground Running|Session 68]] the party exposes [[Biara]] impersonating the queen at [[Isabel's Castle]]. Diane’s Sending is unanswered at that time. In Session 70, the genuine queen is found alive in a concealed antimagic cage and released. She is the great-great-granddaughter of [[Godric Griffith]], as confirmed by the family-tree discovery and subsequent DM clarification. She is distinct from [[Isabelle]], the former queen of Sirvana.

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

- **[[Isabel's Castle]] — [[It Begins...|Session 1]]:** Summoned the adventurers at [[Isabel's Castle]] to investigate the [[Tower of Icarus]] and [[Luciferian Caldera]] for powers that might help reclaim [[The Wastes|the Wastes]] from spreading corruption.
- **[[Falatir's Sacrifice|Session 9]] — Remote mission report:** The party sent a brief update concerning the altered [[Tower of Icarus]], the strange hemisphere, and their investigation of the duergar threat. The surviving wording suggests *[[Sending]]*. The original message reads: “Mission Update: Towers of Icarus investigated. Reduced to one tower. Hemispherical artifact found, corrupting influence. Suppressing duergar for information therein from Mechanical Wonder Founders. Over.” No reply or in-person appearance is recorded in Session 9.




- **[[Lore Galore]] (Session 52):** [[Narci]] says she has been communicating with the queen and that a group of hers is traveling toward Gaia’s Cradle. Rumors of her replacement by a devil are described as lies to sow dissent; a name sounding like Alarak is mentioned, but the source of the rumors remains unidentified. A12 01:54–01:55.

- **[[All the Homies love Garth the Guild Guard]] (Session 58):** [[Garth]] reports her changed behavior, increasing [[Red Church]] influence and less welcoming attitude toward nonhumans. Identity and reasons unresolved in-character.
- **[[Diamonds are a Girl's Best Friend]] (Session 59):** [[Zonk]] reports that Alabaster, the queen's personal aide, has been imprisoned.

- **[[Hit the Ground Running]] (Session 68):** Sending unanswered; [[Biara]] exposed as the impostor. The real Isabel is missing, not confirmed dead. Previous reports are not proof of her personal involvement.

- **[[What Goes Up, Must Come Down]] (Session 70):** Freed from an antimagic cage behind a magically concealed wall. Reports Rose supplied manticores, unidentified sources kept her informed, and the Gilded Lands, Dwarven Forge and Astofen face urgent threats. Promises imperial support; says she can handle retaking the kingdom.

- **[[Telephone with Emily (Missed Session)]] (Session 71):** Hosts a feast and briefs [[Isabelle]]. Ben fairly confidently recalls telling her about Skeletor and the stolen orbs; her response was that the situation was serious and they needed to be recovered. No delivery or explicit release from the original mission is recalled. *Source: [[2026-12-10 Batch 21 Supplemental Clarifications]].*

- **[[Campaigns/Sands of Desolation/Session Journal/Old Friends, New Allies|Session 79]]:** Meets the adventurers in Griffin Home. With the capital rebuilding and residual resistance largely contained, she reports the Gilded Lands are overwhelmed by undead from the Necropolis, that the Griffin Empire and Dwarven Forge have aided containment, and that the northern undead are more organized than the western forces. She prioritizes the Necropolis and its lich, reiterating [[Defeat the Necropolis]]. No deadline is given. She gives Wasabi Meowgi a sparkling arcane smoke when he requests an advance. This is the latest direct audience, not confirmation that every imperial institution or territory has been restored.

## Additional Details


> [!warning]- ✧ Out-of-Character Knowledge
> *Player-only information. Record the source of each revelation and do not treat it as party knowledge.*

> [!note]- ✧ Name distinction
> [[We Invent Consent|Session 42]] recognition concerns the party member [[Isabelle]], former queen of the united Kingdom of Sirvana. This note tracks Queen Isabel of the [[Griffin Empire]]; do not merge identities or change this NPC’s status based on the tavern scene.

**Lineage:** [[Isabel’s Family Tree]] is found in the prison and given to Diane. Wiley subsequently confirms that Isabel is [[Godric Griffith]]’s great-great-granddaughter. The intermediate generations and the identity or membership of the grandmother mentioned in the garbled passage remain unresolved.

> [!note]- Legacy alignment (OOC)
> Prior recorded alignment: **Unaligned**. Independent confirmation was not located in the in-scope evidence review; current alignment metadata is Unknown. The prior value is retained here for provenance, not established canon.
