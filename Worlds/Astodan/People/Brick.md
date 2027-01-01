---
type: Creature
subtype: NPC
date: 01-01-2027
world: Astodan
campaigns:
  - Beyond the Veil
status: Unknown
statusAsOf: null
attitude: Friendly
location: Edgewood (last known, before Hunter's departure)
home: Edgewood
origin: null
affiliations: []
relations:
  - person: "[[Hunter]]"
    type: Childhood best friend and older-brother figure
    certainty: Assumed canon — Hunter's backstory and player clarification
aliases: []
summary: Hoofed tiefling warehouse laborer from Edgewood; Hunter's fiercely loyal childhood friend and older-brother figure.
portrait: "[[z_Assets/Beyond the Veil/Brick.png]]"
tags: []
---

# Brick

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

Brick is a male hoofed [[Tiefling]] from Edgewood's poorer community, known publicly by his nickname rather than his given name. He works as a warehouse laborer. His real name, exact age and family circumstances have not been established.

**Appearance:** Red/terracotta skin, a lean but strong laborer's build, tousled dark wavy hair, pointed ears, two ridged curved dark horns, a long pointed tail and a little facial stubble. His usual look is a worn, loosely laced cream shirt with rolled sleeves, a battered brown vest, patched trousers and inexpensive accessories; the easy, mischievous grin is characteristic. The visual design is that of an attractive, scruffy working-class street rascal rather than a polished adventurer.

**Temperament:** He is not especially bright (part of the reason for his nickname), but has a wicked sense of humor, an easygoing confidence and fierce loyalty. He enjoys getting into trouble with Hunter, egging him on and laughing with him. Their attitudes and sense of humor developed together; Brick reinforced Rusty's confidence and irreverence rather than creating them from nothing.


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

### Before Beyond the Veil — assumed canon

- Brick and Rusty Smith (now [[Hunter]]) were close friends in Edgewood. Brick was the rare person who treated Rusty as an ordinary person instead of making his unusual Harengon heritage the defining feature of their friendship. Rusty saw him as the older brother he never had.
- Brick dared and mocked Rusty into entering the Hunter's Lodge initiation. During the test Rusty secretly enlisted his help carrying some of the game he had hunted. Rusty's success earned him a place in the Lodge and the mentorship of Magnus; Brick remained his closest friend as his life improved.
- Brick and Rusty were together in town when the horn announced the great beast's arrival. After Rusty's success and subsequent falling-out with Magnus, Brick tried to speak with him, but Rusty was unreceptive.
- Following the rooftop attack and loss of his eye, Rusty fled Edgewood and took the name Hunter. His backstory records no later contact with Brick; Hunter wonders whether Brick even knows he survived. Brick's present whereabouts, condition and knowledge of the departure remain unknown.

Hunter misses Brick terribly and feels guilty for having left him behind. He adores and lionizes him, speaks of him with pride, and generally follows any teasing criticism of Brick by emphasizing how wonderful he is. Their relationship is familial in feeling, not established blood kinship.


## Additional Details

- Brick's warehouse work supplies a plausible source of ordinary working-class contacts and familiarity with the older part of town. No specific employer, warehouse organization, mechanical proficiencies, criminal affiliation or class is established.
- Edgewood is a woodland-oriented hunting town with a modest river supplying fresh water and fish, rather than a city built around a major port. Brick's family situation is intentionally open.
- **Art direction:** The attached redder warehouse portrait is the approved visual reference. The image depicts boots, but the written backstory explicitly establishes hooves; the illustration does not override that anatomy. The pipe and background are visual staging, not established habits or historical events.


> [!warning]- ✧ Out-of-Character Knowledge
> *Player-only preparation; do not treat this as knowledge shared by the party.*
>
> **Possible fic continuity:** In the draft of *Hunter and Kyros Fic*, Hunter imagines Brick's voice debating whether Kyros was simply trying to be kind. This illustrates Brick's enduring influence on Hunter, but is not evidence that Brick was physically present, communicated supernaturally, or knows what happened after Hunter left. The fic event is not settled canon.
>
> **Sources:** *Hunter Smith Description and Backstory* (Part 1 / written narrative; assumed canon as designated by Mason); Mason's December 2026 character-development clarifications and approved Brick portrait. *Hunter and Kyros Fic* (Draft 2; possible continuity only). The older outline calls the town Medford, whereas the written backstory names Edgewood; this note follows Edgewood. Other imagined scenes with Rusty and Brick are characterization/art explorations, not records of established events.

