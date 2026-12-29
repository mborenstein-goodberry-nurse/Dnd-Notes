---
type: Creature
subtype: NPC
date: 04-30-2026
world: Astodan
status: Alive
attitude: Hostile
alignment: Unknown
aliases: []
tags: []
summary: Thrax, Founder of Mechanical Wonders and brother of Drax; retrospectively identified as part of the twin-headed dragon that attacked the summit.
campaigns:
- Sands of Desolation
statusAsOf: '[[Campaigns/Sands of Desolation/Session Journal/Perserverance|Perserverance]]'
location: '[[Worlds/Astodan/Places/Helm|Helm]]'
home: null
origin: null
affiliations:
- organization: '[[Worlds/Astodan/Organizations/Mechanical Wonders|Mechanical Wonders]]'
  role: Founder
  status: Unknown
  certainty: Founder confirmed S7; current standing after S46 unknown
- organization: '[[Worlds/Astodan/Organizations/Arcana Unleashed|Arcana Unleashed]]'
  role: Historical member
  status: Former
  certainty: Confirmed retrospective roster; disbanded before Equalizer War
relations:
- person: '[[Worlds/Astodan/People/Drax|Drax]]'
  type: Presented as brother; co-constituent of combined draconic form
  certainty: Earlier presentation and retrospective combined-form identification
- person: '[[Worlds/Astodan/People/Cerax|Cerax]]'
  type: Combined form in which Thrax is a constituent
  certainty: Corroborated retrospective; name provisional
- person: '[[Worlds/Astodan/People/Graves Hellborne|Graves Hellborne]]'
  type: Associate observed departing Helm with combined form
  certainty: S46; wider arrangement unknown
- person: '[[Worlds/Astodan/People/Karnet|Karnet]]'
  type: Reported patron
  certainty: S37; nature and class not established
- person: '[[Campaigns/Sands of Desolation/The Party/Thornwick|Thornwick]]'
  type: Adventurer whose axe and missing son he discussed
  certainty: S38; claim of knowledge not independently verified
portrait: '[[z_Assets/Sands of Desolation/Thrax (Arcana Unleashed).png]]'
---

# Thrax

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

Thrax is a founder of the [[Worlds/Astodan/Organizations/Mechanical Wonders|Mechanical Wonders]] alongside his brother [[Worlds/Astodan/People/Drax|Drax]]. He is knowledgeable in magical smithing, enchantment and ancient dwarven runecraft. At the Sirvana workshop he presented as a black dragonborn with purple eyes; a recurring distinguishing feature is his purple right eye.

Initially cooperative with the party, Thrax later became hostile and barred them from the guild. Retrospective player evidence identifies the brothers as the constituents of the two-headed dragon [[Worlds/Astodan/People/Cerax|Cerax]]; the mechanism and precise in-character discovery date remain unresolved.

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

- **[[Campaigns/Sands of Desolation/Session Journal/Cave Divers be Like|Cave Divers be Like]] (Session 7):** Meets the companions at the Mechanical Wonders' forge alongside his brother [[Worlds/Astodan/People/Drax|Drax]]. Tests an enhanced [[The Wanderer's Guide to the Multiverse/Treasure/Sun Blade|Sun Blade]] belonging to the founders; the sword **was not given to the party**. The brothers offer assistance in exchange for recovering stolen guild tools and opposing duergar raiders. Thrax is friendly toward the party at this encounter, although their assistance is conditional. This historical attitude does not supersede his later Hostile status.


- **[[Amorphous Dreams|Session 11]]:** In a **private** exchange, he told [[Diane]] that the rose-masked woman was called [[Pleasure]] and attempted to help retrieve Diane's blocked childhood memory. Diane recalled a red-and-black two-headed dragon and [[Gavin Aceso]] rescuing her; this does not establish who sealed the memory or identify the dragon.
- **[[We Meet the Fox|Session 12]]:** Joined Drax in investigating the theft of five rings, of which three were recovered. The other two remained missing; the culprit was not proved on the supplied recordings.

- **[[Campaigns/Sands of Desolation/Session Journal/Death of a Wanderer|Death of a Wanderer]] (Session 36):** Meets the party outside the library in Sirvana and takes them to the Mechanical Wonders guild hall; purpose of visit not established.

- **[[Campaigns/Sands of Desolation/Session Journal/Duality of Mason|Duality of Mason]] (Session 37):** Requests a container from the industrial center, discusses old dwarven runecraft, receives necromancy-associated alloy and declines to explain its use. Weary detects magic-dampening materials in the workshop.

- **[[Campaigns/Sands of Desolation/Session Journal/Burn that shit|Burn that shit]] (Session 38):** Disperses the crowd with a roar recognized by Diane, temporarily takes Thornwick’s axe (which later returns by an unclear mechanism), bans the company from the guild, says he sides with the winning side and claims to know where Thornwick’s missing son is and who has him. This is Thrax’s claim, not confirmation of Johnwick’s captor.

- **[[Campaigns/Sands of Desolation/Session Journal/Highlander Rules|Highlander Rules]] (Session 40):** Depicted in the historical Arcana Unleashed portrait (retrospective DM identification).

- **[[Campaigns/Sands of Desolation/Session Journal/The Meetings Keep Dragon On|The Meetings Keep Dragon On]] (Session 45):** **OOC player clarification:** [[Worlds/Astodan/People/Drax|Drax]] and Thrax together constitute the twin-headed dragon; exact in-character discovery date is unknown. The purple right eye is a recurring Thrax feature. The dragon is believed to be the one from Diane’s childhood; mechanical age category is unresolved.

- **[[Campaigns/Sands of Desolation/Session Journal/Perserverance|Perserverance]] (Session 46):** The twin-headed dragon deliberately kills the summit leaders and departs with Graves. Identity attribution is retrospective, and the brothers’ precise transformation and corruption are unknown.


- **[[Campaigns/Sands of Desolation/Session Journal/Lore Galore|Lore Galore]] (Session 52):** Narci recognizes the two-headed dragon, identified in the original journal as Serrax (now provisionally standardized to [[Worlds/Astodan/People/Cerax|Cerax]] per Wiley); she does not know its intentions. No new sighting. Exact spelling and mechanism of the combined form remain unresolved. A12 01:56.

## Additional Details

The combined form’s earlier attack on Diane’s childhood home is a supported identification theory rather than exact confirmed chronology; its apparent confusion, corruption or pain does not establish its motive. The deliberate Helm summit attack is a separate event. The guild’s collective involvement is not established.


> [!warning]- ✧ Out-of-Character Knowledge
> *Player-only information. Record the source of each revelation and do not treat it as party knowledge.*

> [!warning]- ✧ Historical portrait
> Wiley confirms that Thrax was the original Arcana Unleashed member. The historical artwork shown in the overview was previously misnamed Drax; it has been reassigned to Thrax. It is not a verified current portrait. See [[Reconstruction/Sands of Desolation/Sources/DM & Player Clarifications/2026-12-04 and 05 Batch 12 Supplemental Clarifications|December 4–5 supplemental clarifications]]. The historical roster and shared-identity evidence are treated separately below.

> [!warning]- Batch 22 player theory (OOC)
> Zach’s statement that Thrax and Drax were one person at the time depicted received Wiley’s verbal assent; exact period and mechanism remain uncertain. See [[Campaigns/Sands of Desolation/Player Knowledge & Theories/Drax and Thrax Shared Identity Theory|Drax and Thrax Shared Identity Theory]].

> [!warning]- Stage 2 — restricted supplemental evidence
> December 3 Emily corroborates a similar soul split and says she helped develop that story; December 11 Zach states the two were one person and Wiley replies “Yep.” Strong restricted evidence of earlier shared identity, not an exact timeline, original identity, split mechanism or confirmation of identical processes. Compare the separate Intrix/Iferit and trio cases. Thrax is the confirmed historical member of Arcana Unleashed; no additional membership for Drax. The September Soren vision identifies the figure as Drax, which is retained as reported, not definitively corrected. See [[Drax and Thrax Shared Identity Theory]].

> [!warning]- Restricted character knowledge / retrospective evidence
> Dalton’s uncertain retrospective recollection concerning the City of Brass and possible death is testimony only; no established death, new status or location. Compare the earlier shared-identity evidence, not a confirmed split chronology.

> [!warning]- December 16, 2026 — restricted player clarification (OOC)
> Emily describes Thrax and [[Worlds/Astodan/People/Drax|Drax]] as having overrun or taken control of the [[Worlds/Astodan/Places/Dwarven Forge|Dwarven Forge]], characterizing it as effectively their kingdom. This is a player-reported territorial development without independent confirmation of its date, scope, political office, military or administrative mechanism, or the brothers’ present locations. Existing location, status, attitude and affiliations remain unchanged; this is not retroactive proof that their earlier Mechanical Wonders role amounted to rule over the kingdom. [[Reconstruction/Sands of Desolation/Production Supplemental Updates/2026-12-16 - Production Supplemental Update|December 16 Production supplemental update]].

> [!warning]- Session 91.5 — historical Chosen evidence (restricted)
> [[Worlds/Astodan/People/Zayn Elrash|Zayn]] privately names Thrax as a historical Chosen of Vigor in [[Campaigns/Sands of Desolation/Session Journal/The Weight of a Mantle|The Weight of a Mantle (Session 91.5)]]. This is a reported designation prior to the separately evidenced later [[Worlds/Astodan/People/Narci|Narci]]/[[Worlds/Astodan/People/Warrick|Warrick]] history, with no transfer dates or mechanism established. It does not assign [[Worlds/Astodan/People/Drax|Drax]] the same title or membership, alter the combined form or prove the shared-person chronology. See [[Worlds/Astodan/People/Vigor|Vigor]].
>
> *Sources: [[Campaigns/Sands of Desolation/Session Journal/The Weight of a Mantle|The Weight of a Mantle (Session 91.5)]].*
