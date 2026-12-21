---
type: Creature
subtype: NPC
date: 12-09-2026
world: Astodan
campaigns:
- Sands of Desolation
status: Alive
statusAsOf: '[[Krack a Lackin]]'
attitude: Unknown
location: '[[Worlds/Astodan/Places/Hallowed Bastion|Hallowed Bastion]]'
home: null
origin: null
affiliations: []
relations:
- person: '[[Campaigns/Sands of Desolation/The Party/Phoebe|Phoebe]]'
  type: Disciple and bearer of associated amulet
  certainty: Phoebe testimony and S89 encounter
- person: '[[Worlds/Astodan/People/Alathrax|Alathrax]]'
  type: Follower associated with trident
  certainty: Shared presence and Alathrax’s testimony
aliases:
- Cthulhu
summary: Phoebe’s divine patron; last encountered through the transformed kraken host in the Necropolis.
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

The divine patron of [[Phoebe]], also associated with [[Alathrax]]. In S58 Phoebe credits him with protection from the fungus that afflicted her; Isabelle senses the same presence in Phoebe’s amulet and Alathrax’s trident, neither benevolent nor malevolent at that moment. This is not evidence he personally defeated the genie or that the artifacts are identical to each other or his complete identity. Zorth’s later reaction suggests possible conflict with his master, whose identity remains unconfirmed. In S89 the patron enters a transformed undead kraken at least temporarily. The larger entity breaks containment at [[Hallowed Bastion]]; his permanent form, present location beyond that last encounter, and plans remain uncertain. Helpful toward Phoebe in specific interactions is not proof of a party-wide Helpful attitude.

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

- **[[The Scales Tip]] (Session 85):** Says he is bored and grants Phoebe a temporary three-use aquatic/amphibian Conjure Animals charm (action, level 3). Expiration is not definitively established.

- **[[Mother's Wrath]] (S88):** Priest recognizes Phoebe’s connection to her sea god. The separate private impression of a caged force has uncertain attribution.

- **[[Krack a Lackin]] (Session 89):** Phoebe uses her amulet on the undead kraken, which fails a **DC 19 Wisdom save (15)**. The deity enters the transformed body at least temporarily and breaks out of the aquatic exhibit.

- **[[Krack a Lackin]] (S89), continued:** The patron thanks Phoebe, calling her his disciple, and announces that he will begin rebuilding. The host breaks the enclosure, flooding the area. This is the last observed manifestation, not proof of original or permanent form, a permanently undead identity, or a deliberate attack on the party. [[The Rebuilding of the God of the Deep]] remains unresolved.

## Additional Details

> [!warning]- Stage 2 — restricted supplemental evidence
> Emily confirms that the God of the Deep associated with Phoebe’s amulet is Cthulhu. His name was spoken in character but was not recognized by the party; the scene and individual recognition are not precisely anchored. Retain this historical identity note and its links; do not assume the party understands his nature, his rebuilding, his host or his future relationship to Phoebe. [[Reconstruction/Sands of Desolation/Sources/DM & Player Clarifications/2026-12-14 Supplemental Text Clarifications - Owner Relay|December 14 owner-relayed clarifications]].

> [!warning]- Private communications — Phoebe
> In S85, the deity reports Alathrax dealing with skeletal creatures at sea and tells Phoebe to go deeper; this is private testimony, not a public Alathrax status or location update. In [[Part of the Ship, Part of the Crew]] (S86), he tells Phoebe his power wanes farther from the ocean; Diane heard only Phoebe’s side.

**Canonical reference:** Retain God of the Deep as filename and Cthulhu as an alias so the identified deity remains a single record. The spoken name was not recognized by the party; the identity, amulet nature, rebuilding and knowledge boundaries remain qualified in the restricted evidence above.

> [!warning]- December 16, 2026 — restricted player clarification (OOC)
> Emily identifies this deity as **Cthulhu**. She recounts that he anticipated a larger catastrophe and attempted to escape his imprisonment in another dimension through an amulet serving as a doorway to a vessel, intended to be [[Worlds/Astodan/People/Alathrax|Alathrax]]. [[Campaigns/Sands of Desolation/The Party/Phoebe|Phoebe]] and the earlier party stopped the ritual. By Emily’s account, Wiley revealed that the impending threat was the deity’s reason for seeking freedom; Cthulhu later acknowledged that forcing his way out by coercion was not the right path.
>
> Emily states that the S89 transformation of the undead kraken liberated only a fraction of his power, not his full self. Phoebe and Alathrax intend to reach [[Worlds/Astodan/Places/Astofen|Astofen]] to release him properly in hopes of gaining his aid against the coming war. The deity’s imprisonment, vessel and amulet history, motive and plan are player-reported lore. Do not conclude that the wider party recognizes his name, that the amulet has ceased to work, that the transformed host is his final form, that the announced rebuilding in S89 is fully explained, or that the release or alliance is already accomplished.
>
> Emily also describes normally divergent gods cooperating because the crisis threatens their existence. This does not establish membership of a formal coalition or Cthulhu’s place in the Five Creators’ hierarchy. See [[Campaigns/Sands of Desolation/Player Knowledge & Theories/The Five Creators - Retrospective Working Notes|The Five Creators — retrospective working notes]] and [[Reconstruction/Sands of Desolation/Production Supplemental Updates/2026-12-16 - Production Supplemental Update|December 16 Production supplemental update]].
