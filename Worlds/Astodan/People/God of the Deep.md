---
type: Creature
subtype: NPC
date: 12-09-2026
world: Astodan
campaigns:
- Sands of Desolation
status: Unknown
statusAsOf: '[[Krack a Lackin]]'
attitude: Unknown
location: null
home: null
origin: null
affiliations: []
relations: []
aliases: []
summary: Phoebe’s divine patron, not identified by the wider party; transferred into a transformed undead kraken in the Necropolis.
portrait: null
tags: []
---
# God of the Deep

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

The divine patron of [[Phoebe]], who credits him with protecting her from the fungus that afflicted her after her community's destruction. [[Isabelle]] senses the same presence in [[Alathrax]]'s trident and Phoebe's amulet and judges it neither benevolent nor malevolent at that moment. The public interaction with [[Zorth]] suggests he recognizes the patron's significance; the deity's identity and relationship to Zorth's master remain unknown to the party.

In Session 85 he converses with Phoebe through her amulet, reports that Alathrax is dealing with skeletal creatures at sea, and tells her to go deeper. He offers her a temporary [[Charm of Animal Conjuring]]. His true identity remains unknown to the wider party.

Phoebe is privately told the deity’s power wanes as she descends farther from the ocean.

In S89 the patron transfers from Phoebe’s amulet into an undead kraken, transforming it into a much larger entity resembling himself. He thanks her and announces that he will begin rebuilding. The body breaks its containment; its subsequent location and the wider party’s knowledge of its identity and long-term plans remain unresolved.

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


- **[[All the Homies love Garth the Guild Guard]] (Session 58):** Phoebe credits this deity with protecting her from a fungal condition. Isabelle senses the same divine presence in both items; it seems neither benevolent nor malevolent at that moment. The deity’s identity and nature are not established as shared party knowledge.

- **[[Collin Fucks Me In-Game]] (Session 62):** Phoebe receives assurance that help is coming. A massive tentacled entity intervenes, causing Collin to retreat. Table attribution is to Phoebe’s deity; the player tentatively recalls the god himself, but exact manifestation remains uncertain.

- **[[The Scales Tip]] (Session 85):** Communicates through Phoebe’s amulet and grants a temporary three-use aquatic Conjure Animals charm.

- **[[Part of the Ship, Part of the Crew]]** — Discusses waning influence privately through Phoebe’s amulet.
- **[[Mother's Wrath]]** — Priest recognizes Phoebe’s connection to her sea god. A separate private impression of a caged force is reported; the speaker is not established and must not be attributed to this deity yet.

- **[[Krack a Lackin]] (Session 89):** Phoebe uses her amulet on the undead kraken, which fails a **DC 19 Wisdom save (15)**. The deity enters the transformed body at least temporarily and breaks out of the aquatic exhibit.

## Additional Details

> [!warning]- December 16, 2026 — restricted player clarification (OOC)
> Emily identifies this deity as **Cthulhu**. She recounts that he anticipated a larger catastrophe and attempted to escape his imprisonment in another dimension through an amulet serving as a doorway to a vessel, intended to be [[Worlds/Astodan/People/Alathrax|Alathrax]]. [[Campaigns/Sands of Desolation/The Party/Phoebe|Phoebe]] and the earlier party stopped the ritual. By Emily’s account, Wiley revealed that the impending threat was the deity’s reason for seeking freedom; Cthulhu later acknowledged that forcing his way out by coercion was not the right path.
>
> Emily states that the S89 transformation of the undead kraken liberated only a fraction of his power, not his full self. Phoebe and Alathrax intend to reach [[Worlds/Astodan/Places/Astofen|Astofen]] to release him properly in hopes of gaining his aid against the coming war. The deity’s imprisonment, vessel and amulet history, motive and plan are player-reported lore. Do not conclude that the wider party recognizes his name, that the amulet has ceased to work, that the transformed host is his final form, that the announced rebuilding in S89 is fully explained, or that the release or alliance is already accomplished.
>
> Emily also describes normally divergent gods cooperating because the crisis threatens their existence. This does not establish membership of a formal coalition or Cthulhu’s place in the Five Creators’ hierarchy. See [[Campaigns/Sands of Desolation/Player Knowledge & Theories/The Five Creators - Retrospective Working Notes|The Five Creators — retrospective working notes]] and [[Reconstruction/Sands of Desolation/Production Supplemental Updates/2026-12-16 - Production Supplemental Update|December 16 Production supplemental update]].
