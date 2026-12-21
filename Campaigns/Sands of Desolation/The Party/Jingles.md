---
type: Creature
subtype: PC
date: 11-20-2026
campaign: Sands of Desolation
world: Astodan
player: Dalton
race: '[[The Wanderer''s Guide to the Multiverse/Races/Eladrin|Eladrin]]'
class: null
subclass: null
level: 13
startingLevel: 13
status: Presumed Dead
attitude: Friendly
statusAsOf: '[[Campaigns/Sands of Desolation/Session Journal/A Whole Thang|A Whole Thang]]'
home: null
location: Route from Infinite Mausoleum toward Sirvana (exact site unknown)
affiliations: []
relations: []
aliases: []
summary: Autumn eladrin clown played by Dalton; presumed dead after disappearing, leaving his clown nose.
image: '[[z_Assets/Sands of Desolation/Jingles.jpg]]'
tags: []
---
# Jingles

> [!fas-infobox] ✧ Party Member Overview
> ```dataviewjs
> const portrait = dv.current().image;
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
>
> **Player:** `VIEW[{player}]`
>
> **Race:** `=this.race`
>
> **Class:** `$= (() => { function formatPartyClass(character) { const list = value => value == null ? [] : (Array.isArray(value) || dv.isArray(value)) ? Array.from(value) : [value]; const text = value => value == null ? "" : typeof value.markdown === "function" ? value.markdown() : String(value).trim(); const present = value => { const s = text(value); return s !== "" && s.toLowerCase() !== "null"; }; const knownSubclass = value => present(value) && text(value).toLowerCase() !== "unknown"; const classes = list(character.class); const subclasses = list(character.subclass); const classText = classes.filter(present).map(text).join("; "); const subclassText = subclasses.filter(knownSubclass).map(text).join("; "); if (!classText) return subclassText ? "Subclass: " + subclassText : "-"; if (!subclassText) return classText; if (classes.length === subclasses.length && classes.every(present)) { return classes.map((value, i) => text(value) + (knownSubclass(subclasses[i]) ? " (" + text(subclasses[i]) + ")" : "")).join("; "); } return classText + " (Subclasses: " + subclassText + ")"; } return formatPartyClass(dv.current()); })()`
>
> **Level:** `VIEW[{level}]`
>
> **Status:** `INPUT[inlineSelect(option(Active), option(Away), option(Departed), option(Retired), option(Missing), option(Presumed Dead), option(Dead), option(Player Departed), option(Unknown)):status]`
>
> **Home:** `=this.home`
>
> **Last Known Location:** `=this.location`
>
> **Aliases:** `INPUT[inlineList:aliases]`

## Description

**Level history (OOC):** Starting level 13 (Session 28); current/final level 13 at the Session 37 reconstruction checkpoint, based on shared party progression. Presumed dead in Session 34; no later advancement assigned.

An **autumn eladrin** performer known as Jingles, encountered working at a tavern on the approach to [[Worlds/Astodan/Places/Infinite Mausoleum|Infinite Mausoleum]]. He was apparently restrained by an owner to whom he owed a substantial debt. Party members helped him remove his restraints, and he joined their journey. His **class, subclass, individual sheet level, debt arrangements and earlier appearances** remain unverified.

## Background & History

An autumn eladrin entertainer encountered in compulsory tavern service near the Infinite Mausoleum in Session 28. He reported substantial debts and asked for help escaping; the company obtained the key and he removed his restraints, joining the expedition. His account of earlier misadventures and precise debts is not verified. This is his first documented appearance, not necessarily his first-ever appearance.

## Personality & Motivations

An unpredictable clown and entertainer, he sought freedom from his restraints and participated in the company’s chaotic experiments and combat. His godlike appearance and transformations during the ocean-room voyage were Wild Magic effects, probably temporary, not demonstrated divine ascension. His class is unconfirmed despite documented spells.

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

    // Check whether this Character is the quest giver.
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
    dv.header(2, "Related Quests");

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

- **[[Campaigns/Sands of Desolation/Session Journal/To the Infinidungeon!|To the Infinidungeon!]] (Session 28):** Escapes from a tavern arrangement with the party's help, joins the [[Worlds/Astodan/Places/Infinite Mausoleum|mausoleum]] expedition, and uses [[The Wanderer's Guide to the Multiverse/Spells/Polymorph|Polymorph]] on [[Campaigns/Sands of Desolation/The Party/Noisy Owlbear|Noisy Owlbear]], transforming Owlbear into a baboon. The player recalls Jingles may have appeared earlier; this has not been located in the reconstructed history.


- **[[Campaigns/Sands of Desolation/Session Journal/Infinidungeon Explorers|Infinidungeon Explorers]] (Session 29):** Recognized something about the dungeon on an exceptional History check (information lost); summoned ten berserk warriors.
- **[[Campaigns/Sands of Desolation/Session Journal/A Fucking Hydra of all Things...|A Fucking Hydra of all Things...]] (Session 30):** Nearly choked on plant ooze; drew Star and Fates. Ability score selected and use of Fates unknown.
- **[[Campaigns/Sands of Desolation/Session Journal/We Be Fishing|We Be Fishing]] (Session 31):** Experienced temporary-seeming Wild Magic effects including glow, wings and mermaid-like transformation; poisoned during the voyage, exact cause/duration unknown.

- **[[Campaigns/Sands of Desolation/Session Journal/A Whole Thang|A Whole Thang]] (Session 34):** Vanishes, leaving his clown nose coated with a strange substance. The party jars it and retains it in the cart. Presumed dead; the party did not witness or identify the cause.

- **[[Campaigns/Sands of Desolation/Session Journal/Code Names for Gay Sex|Code Names for Gay Sex]] (Session 50):** The company initially believes the nose jar broke during the cart incident.
- **[[Campaigns/Sands of Desolation/Session Journal/Pong Lenis|Pong Lenis]] (Session 51):** Jar confirmed intact and entrusted to [[Campaigns/Sands of Desolation/The Party/Isabelle|Isabelle]]. Separately spilled [[Pink Resin]] has an Outer Plane origin; the nose coating and spilled resin are not proven identical. Neither discovery establishes Jingles’s fate.

**Last known whereabouts:** Traveling from the Infinite Mausoleum toward Sirvana, before confirmed arrival in Sirvana proper. S34 remains last appearance and status checkpoint.

## Additional Details

### Unique Abilities

**Historical build (OOC):** Autumn Eladrin, working level 13, class/subclass and individual sheet level unknown. S28 Polymorph on Owlbear; S29 summons ten berserk warriors (source and control mechanics unknown). S30 genuine Deck of Many Things Star and Fates draws: selected ability score and use of Fates unresolved. S31 glow, wings, mermaid-like transformation and poisoning are historical effects, not lasting features.

### Inventory

Clown nose and strange substance found after S34 disappearance; jar intact and handed to Isabelle S51. No confirmed body, ongoing possession of other items or resolved item effect.

> [!warning]- OOC / source boundaries
> Confirmed PC played by Dalton while temporarily stepping away from Thornwick. Autumn-eladrin identity is player recollection; **class is unknown**. This may not be Jingles' first-ever campaign appearance, so do not add a historical NEW tag without verification.

> [!warning]- Restricted disappearance evidence
> The player retrospectively recalled possible Fox involvement in Jingles’s disappearance (S34 review), but the party witnessed the apparent disappearance, nose and strange substance. No confirmed captor, killer, or actual death. See [[The Disappearance of Mirage and Jingles]].
