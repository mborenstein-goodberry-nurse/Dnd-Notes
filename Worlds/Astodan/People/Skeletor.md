---
type: Creature
subtype: NPC
date: 12-03-2026
world: Astodan
campaigns:
- Sands of Desolation
status: Undead
statusAsOf: '[[The Gay Clicker]]'
attitude: Hostile
location: '[[Worlds/Astodan/Places/Tree of Life|Tree of Life]]'
home: null
origin: null
affiliations: []
relations:
- person: '[[Worlds/Astodan/People/Narci|Narci]]'
  type: Guardian grievously wounded during the theft of the orb
  certainty: Confirmed S57
- person: '[[Worlds/Astodan/People/Xerac|Xerac]]'
  type: Reported subordinate in former master’s hierarchy
  certainty: Grayson’s testimony S83
- person: '[[Worlds/Astodan/People/Nameless Tricorn Skeleton|Nameless Tricorn Skeleton]]'
  type: Self-professed devotee
  certainty: Skeleton testimony S80
aliases: []
summary: Four-armed undead skeletal orb thief, identified retrospectively after the Tree of Life encounter.
portrait: '[[z_Assets/Sands of Desolation/Skeletor - Dalton Artwork.png]]'
tags: []
---
# Skeletor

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

A four-armed undead skeletal figure, retrospectively identified by the player as Skeletor. A metallic object is embedded in his ribcage. He grievously wounded [[Narci]] and escaped with the orb through an arcane gate. He is distinct from [[Vinear]]; whether the party recognized him by name at the time is unverified.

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


No verified encounter through Session 42; see the subsequent Session 57 encounter below.

- **[[The Gay Clicker]] (Session 57):** A four-armed necrotic skeletal figure grievously wounds Narci, feeds part of her body to the orb, and escapes through an arcane gate with it. A metallic object is embedded in its ribcage. The player identifies the creature as Skeletor retrospectively; recognition by the party is not established.

- **[[Campaigns/Sands of Desolation/Session Journal/Castlevania|Castlevania]] (Session 65 — possible association):** During an episode of amnesia Aldren fears an invasion involving Skeletor and the Icar Legion (name uncertain); this is not confirmation of an earlier invasion or of Skeletor’s role.
- **[[Telephone with Emily (Missed Session)]] (Session 71):** Not seen in this session. Ben fairly confidently recalls that Isabelle discussed the encounter and theft of the orbs with Queen Isabel, who wanted them recovered. No new whereabouts or actions established. *Source: [[2026-12-10 Batch 21 Supplemental Clarifications]].*

- **[[Skull and Bones|Skull and Bones]] (July 9, 2026):** A demilich speaks favorably of Skeletor, claims he has retreated and refers to a prophesied reclamation. Testimony only; no direct sighting or verified new location.

- **[[All's Well That Ends Well]] (Session 80):** A [[Nameless Tricorn Skeleton]] outside the western gate professes devotion to Skeletor and names Xerac as master. This is the skeleton’s testimony, not evidence establishing a formal alliance or hierarchy between the two.

- **[[Daniel's Last Session]] (Session 83):** Grayson identifies Skeletor as his former master’s master, supporting a possible hierarchy with Xerac. Testimony only, no new sighting.

- **[[Campaigns/Sands of Desolation/Session Journal/Dying for Pie|Dying for Pie]] (Session 87):** Grayson recalls Skeletor employing ethereal skeletons in the Wastes; no present command or physical presence is established.
- **[[Campaigns/Sands of Desolation/Session Journal/Experimental Gloryholes|Experimental Gloryholes]] (Session 90):** A likeness of Skeletor is found opposite Xerac’s shrine at the fourth-level entrance. This does not identify the deity announced by Vinear or establish that Skeletor personally designed the facilities.

## Additional Details

The metallic object embedded in Skeletor’s ribcage is distinct from the spike associated with Bane and Bastion. The latest direct encounter remains S57 at the Tree of Life. Neither later testimony nor a shrine establishes his current whereabouts or that he commands every undead faction.

**Artwork:** Dalton’s depiction of Skeletor shows a four-armed horned skeleton with dark wings, robes, a book and luminous magical effects. These are visual reference details, not proof of specific powers or equipment in play. *Source: [[2026-12-11 Batch 21 Dalton Supplemental Clarifications]].*

> [!warning]- ✧ Out-of-Character Knowledge
> Skeletor is a younger brother of [[Anuberath]] and brother of [[Asriel]]. Earlier player-reported DM hints describe Skeletor as the principal antagonist and name the three brothers among major antagonist figures. The player’s earlier suspicion concerning Diane’s boundary warning specifically concerns Anuberath, not an established action by Skeletor.
>
> The possible association of the brothers with the Sorcerer Kingdom, Equalizer War and Infinite Mausoleum is not established history. Sources: [[Who Warned Diane at the Foo Fighter Border|boundary warning mystery]]; [[Reconstruction/Sands of Desolation/Batch Records/Batch 12 - Reconstruction Record#Source 06|Batch 12 clarification ledger]].

> [!warning]- Batch 22 player theory (OOC)
> Mason strongly suspects Skeletor is Karnet following Emily’s attempted explanation and Wiley’s smile. This is not established identity. See [[Campaigns/Sands of Desolation/Player Knowledge & Theories/Karnet Is Skeletor Theory|Karnet Is Skeletor Theory]].

> [!warning]- December 16, 2026 — restricted player clarification (OOC)
> Emily explains that the purpose of merging the planes is to **reset the world**. She describes Skeletor’s motive as revenge for the destruction of his world in the [[Worlds/Astodan/History/Equalizer War|Equalizer War]]: destroy the existing world and rebuild what he considers a better one on its ruins. This is Emily’s reported lore about his overall objective, not a new encounter, confirmed current location, precise method or exhaustive account of his motivations. The exact historical relationship to Scorpinox, his identity, and the details of the intended replacement world remain undisclosed.
>
> Emily separately speculates that Skeletor might be trying to restore people lost in the ancient catastrophe; she explicitly says she does not know. Do not establish a spouse, children, resurrection plan, historical life span, or identify him with Karnet on the basis of the conversation. Nor does this establish that the Fox or every ally shares his goal.
>
> See [[Campaigns/Sands of Desolation/Mysteries/The Necrotic Spires|The Necrotic Spires]], [[Campaigns/Sands of Desolation/Player Knowledge & Theories/The Missing Army Theory|The Missing Army Theory]], and [[Reconstruction/Sands of Desolation/Production Supplemental Updates/2026-12-16 - Production Supplemental Update|December 16 Production supplemental update]].

> [!warning]- Session 91.5 — historical Chosen evidence (restricted)
> [[Worlds/Astodan/People/Zayn Elrash|Zayn]] names Skeletor as a historical Chosen of [[Worlds/Astodan/People/Guile|Guile]] in [[Campaigns/Sands of Desolation/Session Journal/The Weight of a Mantle|The Weight of a Mantle (Session 91.5)]]; his present title, exact tenure, selection route and motives then remain unknown. Four of the five historical bearer names overlap the established [[Worlds/Astodan/Organizations/Arcana Unleashed|Arcana Unleashed]] roster; Skeletor appears instead of [[Worlds/Astodan/People/Karnet|Karnet]]. This strengthens [[Campaigns/Sands of Desolation/Player Knowledge & Theories/Karnet Is Skeletor Theory|Karnet Is Skeletor Theory]] circumstantially, not an identity or historical membership confirmation. Keep both records separate.
>
> *Sources: [[Campaigns/Sands of Desolation/Session Journal/The Weight of a Mantle|The Weight of a Mantle (Session 91.5)]].*
