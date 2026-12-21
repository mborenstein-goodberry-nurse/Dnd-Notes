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
summary: Drax, Founder of Mechanical Wonders and brother of Thrax; retrospectively identified as part of the twin-headed dragon that attacked the summit.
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
relations:
- person: '[[Worlds/Astodan/People/Thrax|Thrax]]'
  type: Presented as brother; co-constituent of combined draconic form
  certainty: Earlier presentation and retrospective combined-form identification
- person: '[[Worlds/Astodan/People/Cerax|Cerax]]'
  type: Combined form in which Drax is a constituent
  certainty: Corroborated retrospective; name provisional
- person: '[[Worlds/Astodan/People/Graves Hellborne|Graves Hellborne]]'
  type: Associate observed departing Helm with combined form
  certainty: S46; wider arrangement unknown
portrait: null
---

# Drax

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

At his first recorded appearance in Session 3, Drax presented as an imposing **red dragonborn**, wearing armor beneath his clothing and carrying two swords. His true draconic nature was **not known to the party then**. Later records establish other aspects of his identity, but those were not known at this first encounter.

- **Session 7:** Diane reunited with Drax at the [[Worlds/Astodan/Organizations/Mechanical Wonders|Mechanical Wonders]]' forge in [[Worlds/Astodan/Places/Anvil's Flame|Anvil's Flame]]. He and his brother [[Worlds/Astodan/People/Thrax|Thrax]] were introduced as Founders. Drax judged the hemisphere extraordinarily old (possibly from the Equalizer War), fitted a protective metal plate, and **returned it to the party**.
- The brothers offered further analysis in exchange for help against the duergar raids. Drax accepted **300 gp** for three commissioned effects: +1 scale mail for Diane (100 gp), +1 bloodwell vial for Weary (50 gp), and *[[The Wanderer's Guide to the Multiverse/Spells/Hex|Hex]]* once per long rest added to the vial (150 gp). A companion supplied 10 gp toward the total; the payer's identity is unknown. **Drax took the equipment for work; completion by S12 was later confirmed, but exact delivery was not witnessed** ([[Campaigns/Sands of Desolation/Session Journal/Cave Divers be Like|Session 7]]).
- `location` is the **last confirmed meeting place**, not a claim Drax remains there permanently.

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

- **Session 3 — first encounter:** [[Diane]] met Drax as a red dragonborn after her interview with [[Pleasure|the rose-masked woman]]. He treated her wound, said he had purchased the freedom of ten other captives, and gave her a small sigil of a **dragon pierced by a sword**. The live recording describes a sword going through the dragon; the original notes specify **through its heart**. He called himself **Drax the Founder** and said he could be found in the [[Dwarven Forge]]. The party did **not** know he was a dragon, and no explicit link between the sigil and any named organization was established then.
- **Later evidence — Session 7 notes:** The original Google Docs notes identify Drax and [[Thrax]] as founders of the [[Mechanical Wonders]]. His true nature as a dragon and his later affiliation must not be retroactively treated as Session 3 knowledge; the session of that separate draconic revelation remains to be verified.



- **[[Amorphous Dreams|Session 11]]:** The guild awarded **500 gp per adventurer** after the defeated raiders and recovered equipment were reported. Drax described Gideon's hemisphere as the destructive half of a vast **rejuvenation engine** with its corresponding restoring half missing; the assembled mechanism might affect the Wastes. He associated the machine's age with the Equalizer era, not a confirmed wartime origin.
- **By [[We Meet the Fox|Session 12]] — commissioned enchantments:** The player later confirmed Drax had completed Diane’s +1 scale mail and Weary’s +1 / Hex-enhanced bloodwell vial. **No exact pickup or handoff scene survives in the recordings**; the statement that completion was unverified in Session 7 remains true as of that earlier point.
- **[[We Meet the Fox|Session 12]]:** With Thrax, investigated the theft of five guild rings. Three were recovered, and the identity of whoever retained the other two was not independently established. The guild prepared supplies for the party's journey.

- **[[Campaigns/Sands of Desolation/Session Journal/The Meetings Keep Dragon On|The Meetings Keep Dragon On]] (Session 45):** **OOC player clarification:** [[Worlds/Astodan/People/Thrax|Thrax]] and Drax together constitute the twin-headed dragon; exact in-character discovery date is unknown. The purple right eye is a recurring Thrax feature. The dragon is believed to be the one from Diane’s childhood; mechanical age category is unresolved.

- **[[Campaigns/Sands of Desolation/Session Journal/Perserverance|Perserverance]] (Session 46):** The twin-headed dragon deliberately kills the summit leaders and departs with Graves. Identity attribution is retrospective, and the brothers’ precise transformation and corruption are unknown.


- **[[Campaigns/Sands of Desolation/Session Journal/Lore Galore|Lore Galore]] (Session 52):** Narci recognizes the two-headed dragon, identified in the original journal as Serrax (now provisionally standardized to [[Worlds/Astodan/People/Cerax|Cerax]] per Wiley); she does not know its intentions. No new sighting. Exact spelling and mechanism of the combined form remain unresolved. A12 01:56.

## Additional Details

The combined form’s earlier attack on Diane’s childhood home is a supported identification theory rather than exact confirmed chronology; its apparent confusion, corruption or pain does not establish its motive. The deliberate Helm summit attack is a separate event. The guild’s collective involvement is not established.


> [!warning]- ✧ Out-of-Character Knowledge
> *Player-only information. Record the source of each revelation and do not treat it as party knowledge.*

> [!warning]- ✧ Historical portrait correction
> The handwritten name Drax was corrected by Wiley: Thrax was the original Arcana Unleashed member. Do not assign Drax a historical affiliation on this evidence. See [[Reconstruction/Sands of Desolation/Sources/DM & Player Clarifications/2026-12-04 and 05 Batch 12 Supplemental Clarifications|December 4–5 supplemental clarifications]].

> [!warning]- Batch 22 player theory (OOC)
> Zach’s statement that Drax and Thrax were one person at the time depicted received Wiley’s verbal assent; exact period and mechanism remain uncertain. See [[Campaigns/Sands of Desolation/Player Knowledge & Theories/Drax and Thrax Shared Identity Theory|Drax and Thrax Shared Identity Theory]].

> [!warning]- Private evidence — [[The Unforgetting]]
> Emily’s September account identifies the fifth figure as Drax, standing apart in thought. The existing roster names Thrax as original fifth member; identity in this vision is unresolved. No membership or shared-identity conclusion inferred. Reported vision from Soren’s perspective, not independently verified historical fact or party knowledge.

> [!warning]- Stage 2 — restricted supplemental evidence
> December 3 Emily corroborates a similar soul split and says she helped develop that story; December 11 Zach states the two were one person and Wiley replies “Yep.” Strong restricted evidence of earlier shared identity, not an exact timeline, original identity, split mechanism or confirmation of identical processes. Compare the separate Intrix/Iferit and trio cases. Thrax is the confirmed historical member of Arcana Unleashed; no additional membership for Drax. The September Soren vision identifies the figure as Drax, which is retained as reported, not definitively corrected. See [[Drax and Thrax Shared Identity Theory]].

> [!warning]- Stage 2 — restricted supplemental evidence
> November 27 retrospective recollection tentatively attributed Diane’s memory alteration to Drax while confusing the two names. Session 45 records Gavin acknowledging that he sealed her traumatic memories. Do not assign an additional memory spell to either dragon without evidence.

> [!warning]- December 16, 2026 — restricted player clarification (OOC)
> Emily describes Drax and [[Worlds/Astodan/People/Thrax|Thrax]] as having overrun or taken control of the [[Worlds/Astodan/Places/Dwarven Forge|Dwarven Forge]], characterizing it as effectively their kingdom. This is a player-reported territorial development without independent confirmation of its date, scope, political office, military or administrative mechanism, or the brothers’ present locations. Existing location, status, attitude and affiliations remain unchanged; this is not retroactive proof that their earlier Mechanical Wonders role amounted to rule over the kingdom. [[Reconstruction/Sands of Desolation/Production Supplemental Updates/2026-12-16 - Production Supplemental Update|December 16 Production supplemental update]].
