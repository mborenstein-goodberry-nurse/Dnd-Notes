---
type: Creature
subtype: NPC
date: 12-03-2026
world: Astodan
campaigns:
- Sands of Desolation
status: Unknown
statusAsOf: null
attitude: Unknown
location: null
home: null
origin: null
affiliations:
- organization: '[[Worlds/Astodan/Organizations/Arcana Unleashed|Arcana Unleashed]]'
  role: Historical member
  status: Former
  certainty: Confirmed retrospective roster; group disbanded
relations:
- person: '[[Worlds/Astodan/People/Quoth|Quoth]]'
  type: Long-standing companion
  certainty: Owner confirmation of historical animal companion
- person: '[[Campaigns/Sands of Desolation/Other/Arthur Morgan|Arthur Morgan]]'
  type: Adventurer who previously helped stabilize him
  certainty: Owner retrospective account; later encounter restricted
- person: '[[Worlds/Astodan/People/Graves Hellborne|Graves Hellborne]]'
  type: Former comrade in Arcana Unleashed
  certainty: Corroborated historical roster
aliases:
- Zayn
- Zayine
- Zayne
- Zaiyne
summary: Historical Arcana Unleashed member identified in the existing portrait record; later history retained separately as OOC lore.
portrait: '[[z_Assets/Sands of Desolation/Zayn Elrash (Arcana Unleashed).png]]'
tags: []
---
# Zayn Elrash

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
> *Historical portrait — Arcana Unleashed era; not a verified current appearance.*
>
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

A historical member of [[Worlds/Astodan/Organizations/Arcana Unleashed|Arcana Unleashed]], identified by the later artwork conversation and the player’s clarification of his full name. The historical portrait is described as depicting a purple-eyed figure with imperial banners; the significance of those banners is not established. His role and present circumstances were not established by the Session 40 account.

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

- **[[Campaigns/Sands of Desolation/Session Journal/Highlander Rules|Highlander Rules]] (Session 40):** The group discovers the Arcana Unleashed portrait. The existing painting note names Zayn (originally spelled Zayine), but Zach’s account does not document the party identifying him at the ball.

- **Earlier encounter (undated):** Arthur and Thornwick, while drunk, discover Zayn severely injured and on life support beneath the Pirate King’s castle. Quoth tends him; Arthur uses substantial Lay on Hands to help him, unaware of his past. The exact date and healing amount remain unverified.

> [!warning]- December 29 — earlier stabilization and family context (restricted)
> Emily corroborates Mason's earlier [[Campaigns/Sands of Desolation/Session Journal/A Voice in the Void|Session 80.5]] background recollection: drunken Soren and Thornwick accidentally entered hidden subterranean chambers in [[Worlds/Astodan/Places/New Phyrexia|New Phyrexia]]; birdlike/bipedal [[Worlds/Astodan/People/Quoth|Quoth]] led them to [[Worlds/Astodan/People/Zayn Elrash|Zayn Elrash]], catatonic on life support. He presented the attack on his master sympathetically; [[Campaigns/Sands of Desolation/Other/Arthur Morgan|Arthur]] rolled a natural 1 Insight and poured healing into Zayn. Monitors appeared more stable but he did not appear fully recovered. Exact date, amount, control transition and apparatus remain unknown; Quoth's bipedal form is historical recollection, not a current status determination. Reciprocity is Emily's interpretation of Zayn's later aid, not an established motive. Emily relays Zayn’s account of Graves as a loving father who gave up piracy for his children; she attributes his daughter’s paralysis to him but does not know the circumstances. Zayn regards Graves’s present behavior as abnormal even accounting for Hostility. Prior [[Campaigns/Sands of Desolation/Session Journal/The Weight of a Mantle|Session 91.5]] clarification distinguishes a separate spell and proposed clarity cube from the mantle effects; the cube has not been used. Emily theorizes that Sylas conditioned Graves using a similar trigger-word method to the trio. She says Graves discouraged her characters from talking to Zayn and suggested fetching Sylas; she suspects Sylas is nearby but has not seen him. Do not establish the culprit, an identical spell, presence/location, exact injury or mechanism. Oni form is observed, but exact supernatural type is a Wiley question.
>
> Source: [[Reconstruction/Sands of Desolation/Production Supplemental Updates/2026-12-29 - Lore and Theory Evidence Supplement|December 29 evidence supplement]].

## Additional Details

The undated encounter with Arthur and Thornwick does not establish dates of recovery or a current publicly known location. Quoth’s previous animal-companion statistics and current form are not interchangeable.

> [!warning]- ✧ Arcana Unleashed — retrospective artwork and lore
> The player confirms that Elrash is his surname and that he was a major antagonist of Shadows Over Mourn. The lore contributor describes a fight that severely injured him; he was kept in stasis until [[Campaigns/Sands of Desolation/Other/Arthur Morgan|Arthur Morgan]] stabilized him and then rebuilt himself with mechanical parts. The contributor attributes both his own and [[Worlds/Astodan/People/Graves Hellborne|Graves Hellborne]]’s cybernetic alterations to Zayn’s work. The suggestion that Heat Metal would affect him is OOC commentary, not a demonstrated or adjudicated result. His return, the fight, stabilization and later appearance are not dated to Session 40.
> Source: [[Reconstruction/Sands of Desolation/Batch Records/Batch 12 - Reconstruction Record#Source 05|Arcana Unleashed supplemental evidence]].
>
> The historical artwork is displayed in the overview.
>
> **Later cybernetic appearance**
> ![[z_Assets/Sands of Desolation/Zayn Elrash (Cybernetic Form).png|240]]

> [!note]- Private character knowledge / reconstruction context
> [[A Voice in the Void]] (80.5): Zayn addresses Arthur as his former savior and promises to restore him. He describes the recall mechanism, Damien and Soren’s condition, and Sylas’s past intervention, then instructs Quoth to find Arthur’s parents. This is private to Arthur. Zayn’s alive status and location in this scene are not promoted to general party knowledge; his profile retains the earlier public-facing metadata. The previous-campaign antagonist history remains in its existing OOC callout.

> [!warning]- Private evidence — [[The Unforgetting]]
> Appears to dissuade Graves, then gestures for him to pull the lever. No dialogue is audible. Reported vision from Soren’s perspective, not independently verified historical fact or party knowledge.

> [!warning]- Stage 2 — restricted supplemental evidence
> Emily's October 1, 2024 hint in the discussion about Ingrail and Elrash suggests a friendship rather than subordination. The referred individual is not unambiguously identified because the original image is absent. No formal hierarchy, orders or original homeland is established.

> [!warning]- Restricted character knowledge / retrospective evidence
> See [[Reconstruction/Sands of Desolation/Grand Campaign Review/Private Encounter - The Trio in the Pirate Kingdom|Private Encounter — The Trio in the Pirate Kingdom]] for the later restricted report: an imitation Arthur programmed by Zayn, a reported sister helping Damien, and Arthur’s consciousness trapped without control in a large ape-like construct. Do not infer that the original Arthur is a robot, identify the sister, or change Zayn’s public status/location. Earlier rescue, cybernetic reconstruction and private S80.5 promises retain their separate evidence boundaries.

> [!warning]- December preliminary one-shot report (OOC)
> Emily reports an extensive private conversation involving [[Campaigns/Sands of Desolation/Other/Damien Castellanos|Damien]]/[[Campaigns/Sands of Desolation/Other/Soren|Soren]] and Zayn. The full [[Campaigns/Sands of Desolation/Session Journal/The Weight of a Mantle|Session 91.5]] recap and later answers are now available (see below); possible Wulfric name, [[Worlds/Astodan/People/Sylas|Sylas]]/[[Worlds/Astodan/People/Graves Hellborne|Graves]] influence and background details are recorded in [[Reconstruction/Sands of Desolation/Production Supplemental Updates/2026-12-27 - Production Supplemental Update|December 27 Production supplemental update]]. The preliminary excerpt alone did not establish the full conversation or timeline; no public status or location update is inferred. [[Reconstruction/Sands of Desolation/Sources/DM & Player Clarifications/2026-12 - Emily Preliminary One-Shot Texts.txt|Emily’s preliminary one-shot texts]].

> [!warning]- Session 91.5 — former Dread Chosen and private encounter (restricted)
> [[Campaigns/Sands of Desolation/Session Journal/The Weight of a Mantle|The Weight of a Mantle (Session 91.5)]]: [[Campaigns/Sands of Desolation/Other/Damien Castellanos|Damien]] meets Zayn while his sister’s mechanical spinal support is being repaired after her leg fails. Zayn recalls the five historical Chosen, identifies himself as former [[Worlds/Astodan/People/Dread|Dread]]’s Chosen, says Dread and [[Worlds/Astodan/People/Hostility|Hostility]] can compel their bearers to embody the domain, and expresses relief at no longer creating the wretched slugs. Emily estimates his tenure at about **80 years** pending timeline verification and explicitly says relinquishment reverses mantle effects; she describes his present sheepish, talkative, nerdy demeanor. His exact relinquishment process, date and successor are unknown.
>
> He misses his former life as an adventurer and regrets leaving [[Worlds/Astodan/People/Graves Hellborne|Graves]], whom he calls his brother in a non-biological sense per Emily. He believes Graves’s changed behavior exceeds [[Worlds/Astodan/People/Hostility|Hostility]] alone; reacts with surprise to [[Campaigns/Sands of Desolation/Other/Damien Castellanos|Damien]]’s report of trigger-word conditioning, describing [[Worlds/Astodan/People/Sylas|Sylas]]’s earlier suggestion and Graves’s refusal; and supplies a clear cube intended to restore Graves’s mental clarity. Emily’s theory of a separate spell and possible conditioning chain is not an established caster/mechanism.
>
> Zayn says he altered [[Campaigns/Sands of Desolation/Other/Arthur Morgan|Arthur]]’s wartime construct to protect his soul because Arthur previously saved his life. He describes disrupting its beholder eye/dome with [[Campaigns/Sands of Desolation/Other/Beholder Piss|Beholder Piss]] so only Arthur can operate the internal ejection mechanism. The preliminary name **Redeemer** is reported, not independently verified; no extraction has occurred. Emily also separately recalls Zayn saying he and the boys would be on opposing sides in an upcoming war, with exact sides, scene and motives unknown. Neither traveling party has established knowledge of this encounter; public status/location, allegiance and mechanics remain unchanged.
>
> *Sources: [[Campaigns/Sands of Desolation/Session Journal/The Weight of a Mantle|The Weight of a Mantle (Session 91.5)]]; [[Reconstruction/Sands of Desolation/Sources/DM & Player Clarifications/2026-12 - Emily Preliminary One-Shot Texts.txt|Emily’s preliminary one-shot texts]]; [[Reconstruction/Sands of Desolation/Sources/DM & Player Clarifications/2026-12-29 - Emily Session 91.5 Follow-Up.txt|Emily’s December 29 follow-up]].*
