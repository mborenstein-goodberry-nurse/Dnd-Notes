---
type: Creature
subtype: NPC
date: 04-23-2026
world: Astodan
status: Undead
attitude: Mixed
summary: 'Ancient Necropolis lich and former patron of Grayson; younger incarnation previously defeated in the Shadowfell. A separate false likeness is destroyed in S91; the true lich’s current whereabouts are unknown.'
alignment: Unaligned
aliases: []
tags: []
campaigns:
- Sands of Desolation
statusAsOf: '[[We Give a Celestial a Piss Kink]]'
location: '[[Hallowed Bastion]]'
home: null
origin: null
affiliations: []
relations:
- person: '[[Falatir]]'
  type: Bound by soul-service contract; Falatir owes posthumous service
  certainty: Confirmed
- person: '[[Grayson]]'
  type: Former patron and master
  certainty: Historical pact confirmed; separation self-reported
- person: '[[Skeletor]]'
  type: Reported superior (Grayson’s former master’s master)
  certainty: Grayson’s testimony
portrait: null
---
# Xerac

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



An ancient lich seen at the conclusion of the Blood Games. He killed a hydra with *[[The Wanderer's Guide to the Multiverse/Spells/Finger of Death|Finger of Death]]*, possessed a shard important to [[Falatir]], and referred to [[Duke Ingrail]] as a source of corpses. He said he had been confined there for centuries. This does not independently establish his leadership or ownership of the Hallowed Bastion. In [[Skull and Bones]], a younger Xerac is resurrected at a ruined Shadowfell battlefield and subsequently defeated as a demilich iteration. The original and younger incarnations are not reliably distinguishable in later encounters. The player-only explanation of their origin and survival is recorded below.

- **Session 9 disclosure (not a physical appearance):** Grayson Underwood's patron was identified as **Xerac** ([[Campaigns/Sands of Desolation/Session Journal/Falatir's Sacrifice|Session 9]]). The group did not meet Xerac again during that session, so the prior last-seen metadata is retained. His confirmed **lich** nature supports the newly formalized `Undead` NPC status.

Grayson describes a former master’s hierarchy involving Skeletor, claims Xerac pursues him, and recalls Xerac experimenting on undead in the fourth-level laboratory. The signet required by an undead patrol, statue and Danse Macabre commands establish ongoing influence in the Necropolis, not a direct sighting of Xerac in these sessions.

Anyone attributes their composite undead creation to Xerac. The party’s exploration exposes the shrine’s reaction to library books, the magical containment infrastructure and arena soul-powered revival; exact responsibility for every mechanism remains unproven.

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


- **Session 3 / Session 4 recap:** Appeared after the arena battle and killed an approaching hydra.
- **Session 4:** Made a contract binding Falatir's soul and future service in exchange for a shard. The contract states that the claim passes to a successor if the lich dies; no current successor is known. Released the party after they accepted responsibility for three newcomers. He remained alive when they left.

- **[[What Goes Up, Must Come Down]] (Session 70):** Not seen. During the audience, the adventurers describe him as ruler of the [[Hallowed Bastion|Necropolis]] and recall its practices of replacing body parts with those of defeated creatures. Isabel reports undead spilling into the Gilded Lands; precise current operations unverified.

- **[[Skull and Bones]] (Session 76, July 9, 2026):** Wynn resurrects the corpse of a high-ranking battlefield commander after Jonks counters his Speak with Dead attempt. The commander is a younger Xerac. The party later destroys a demilich identified as his iteration. Multiple copies are discussed; Mason arrived late. Wiley later clarifies the origin and survival of the younger incarnation, recorded separately below.

- **[[All's Well That Ends Well]] (Session 80):** A [[Nameless Tricorn Skeleton]] outside the western gate professes devotion to Skeletor and names Xerac as master. This is the skeleton’s testimony, not evidence establishing a formal alliance or hierarchy between the two.

- **[[Daniel's Last Session]] (Session 83):** Grayson claims to have left his service and describes Skeletor as his former master’s master.
- **[[Anyone and Everyone]] (Session 84):** Grayson recalls the fourth-level undead laboratory and teleportation between levels during his service.
- **[[The Scales Tip]] (Session 85):** Patrol demands his signet. Party destroys two death crystals powering Danse Macabre circles and finds his statue with shifting scales; cause unknown.

- **[[Part of the Ship, Part of the Crew]]** — Anyone credits Xerac with making them from multiple individuals. Library books appear connected to his statue and shifting scales.
- **[[Mother's Wrath]]** — Priest expends ethereal skeleton souls to revive beasts within his Necropolis; Xerac is not personally encountered.

- **[[Campaigns/Sands of Desolation/Session Journal/Lich, Please|Lich, Please]] (Session 91):** The Material Plane party defeats a lich in Xerac’s likeness at Hallowed Bastion. Grayson recognizes the foe with **[[Insight]] 18** as a magically created copy intended to delay intruders. No confirmed sighting of the true Xerac; last known location remains a historical checkpoint, not present whereabouts. The false lich’s defeat and the older younger/demilich iteration are not established as the same entity.

## Additional Details


> [!warning]- ✧ Out-of-Character Knowledge
> *Player-only information. Record the source of each revelation and do not treat it as party knowledge.*

> [!warning]- December 15, 2026 — restricted player knowledge
> Wiley confirms that the resurrection produced a distinct incarnation in Xerac’s younger body with knowledge and mindset from the earlier period, while the original continued independently. The younger incarnation’s destruction returned it to its associated phylactery. Wiley describes this as a copy, not the straightforward extraction of the entire original soul from its phylactery. Two Xeracs exist as of this conversation; how their souls are related, how many phylacteries exist, whether they communicate, and which incarnation is directing which operations are not established. The location of the phylactery is unknown.
>
> Wiley explains that a lich’s phylactery provides a location at which it can form a new body after destruction; in this campaign it may be concealed in a person or augmentation, but must be physical and complete. His suggestion that Xerac may be with Skeletor in the Sands/Wastes is tentative, not an established sighting or phylactery location. Grayson was never told the location.
>
> Keep one profile unless separate identities, interactions or roles are established in play. Do not treat the explanation as shared character knowledge. See [[Xerac's Iterations]] and [[Reconstruction/Sands of Desolation/Production Supplemental Updates/2026-12-15 - Production Supplemental Update|December 15 Production supplemental update]].

> [!warning]- Session 91 — supplemental explanation (OOC)
> Wiley outlines the false lich’s Soul Siphon (qualifying reduction below zero would kill the victim and trap the soul, later sent to its master; no PC suffered this outcome) and discusses two Xerac iterations, phylactery/reformation and defensive versus aggressive heads. Some antecedents are unclear; do not assign the false copy to one of the established iterations, infer a third independently surviving Xerac, or establish a phylactery location.
>
> *Source: [[Reconstruction/Sands of Desolation/Live Session Records/Session 91 - Reconstruction Record|Session 91 reconstruction record]].*
