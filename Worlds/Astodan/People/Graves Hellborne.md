---
type: Creature
subtype: NPC
date: 04-21-2026
world: Astodan
status: Alive
summary: Pirate King of New Phyrexia; reportedly raised Damien, forcibly extracted Arthur (believed dead in Session 46), and
  departed with the twin-headed dragon.
attitude: Hostile
alignment: Unknown
aliases:
- Pirate King
tags: []
campaigns:
- Sands of Desolation
statusAsOf: '[[Campaigns/Sands of Desolation/Session Journal/Perserverance|Perserverance]]'
location: '[[Worlds/Astodan/Places/Helm|Helm]]'
home: null
origin: null
affiliations:
- organization: '[[Worlds/Astodan/Organizations/Arcana Unleashed|Arcana Unleashed]]'
  role: Historical member
  status: Former
  certainty: Confirmed retrospective roster; group disbanded
relations:
- person: '[[Worlds/Astodan/People/Pleasure|Pleasure]]'
  type: Previous business associate
  certainty: Confirmed S16; nature of arrangements unknown
- person: '[[Worlds/Astodan/People/Joey|Joey]]'
  type: Reported emissary sent to retrieve the company
  certainty: Joey’s testimony S15
- person: '[[Campaigns/Sands of Desolation/The Party/Grayson|Grayson]]'
  type: Business contact; subject of reported dice wager
  certainty: S15 conversation and S16 written accounts; precise wager disputed
- person: '[[Campaigns/Sands of Desolation/The Party/Amorpha|Amorpha]]'
  type: Adventurer who recognized him as a dream figure
  certainty: S15 recognition; reason unknown
- person: '[[Campaigns/Sands of Desolation/Other/Damien Castellanos|Damien Castellanos]]'
  type: Person Graves reportedly raised following enslavement; later adversary
  certainty: Damien’s historical account S43 and shared goal S66; no established parentage
- person: '[[Campaigns/Sands of Desolation/Other/Arthur Morgan|Arthur Morgan]]'
  type: Individual forcibly extracted from the shared body
  certainty: Confirmed S46; believed dead at that checkpoint, later reported alive S89
- person: '[[Worlds/Astodan/People/Cerax|Cerax]]'
  type: Combined dragon with whom Graves departed Helm
  certainty: Observed S46
- person: '[[Worlds/Astodan/People/Zayn Elrash|Zayn Elrash]]'
  type: Former comrade in Arcana Unleashed
  certainty: Historical roster corroborated
- person: '[[Campaigns/Sands of Desolation/Other/Soren|Soren]]'
  type: Adventurer who shares Damien’s declared goal of killing Graves
  certainty: Public S66 account; no biological parentage established
portrait: '[[z_Assets/Sands of Desolation/Graves Hellborne (Arcana Unleashed).png]]'
---

# Graves Hellborne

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

**Graves Hellborne** is the **Pirate King** of [[Worlds/Astodan/Places/New Phyrexia|New Phyrexia]]. The company meets his court in [[Campaigns/Sands of Desolation/Session Journal/Blueberry Weary|Session 14]] and returns in [[Campaigns/Sands of Desolation/Session Journal/The Session of Surge|Session 15]]. He is associated with five guilds: **Sewer Rats, Flesh Takers, Extortionists, Brutalizers,** and [[Worlds/Astodan/Organizations/Phantom Blades|Phantom Blades]]. His precise arrangement with each guild remains unknown. His schnauzer is named **Spore**.

[[Campaigns/Sands of Desolation/The Party/Amorpha|Amorpha]] recognizes Graves as the scarred, pirate-like figure from her earlier dreams; his reason for appearing to her remains unexplained. He also discusses private business with [[Campaigns/Sands of Desolation/The Party/Grayson|Grayson]] in Session 15. Arthur seems familiar with him in Session 14, but any deeper alliance is unconfirmed.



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

- **[[Campaigns/Sands of Desolation/Session Journal/Blueberry Weary|Session 14]]:** The company reaches his kingdom, learns of the five guilds, and encounters his court; **Damascus** is reported as the Phantom Blades' leader (spelling provisional).
- **[[Campaigns/Sands of Desolation/Session Journal/The Session of Surge|Session 15]]:** Speaks to Grayson about undisclosed business; Grayson then leaves by magic with Creed. Graves identifies or confirms the name of his dog, Spore, and estimates a stolen Brutalizers necklace at 50–100 gp. Amorpha directly recognizes him as her dream visitor.

- **[[Campaigns/Sands of Desolation/Session Journal/A Nice Chat with the Pirate King|A Nice Chat with the Pirate King]] (Session 15.5):** Weary has a private audience with Graves; see the restricted account below.

- **[[Campaigns/Sands of Desolation/Session Journal/A Deal Broken|A Deal Broken]]:** Asked the company to leave his meeting room to make way for [[Worlds/Astodan/People/Pleasure]], with whom he reportedly had prior arrangements. Separate written sources (original journal and Zach’s notes) report a dice contest against Graves, with Grayson winning freedom. Wiley’s retrospective clarification describes Grayson winning his soul back from a lich. Do not equate the opponents or infer an intermediary; exact terms, chronology and relationship between the accounts remain uncertain.

- **[[Campaigns/Sands of Desolation/Session Journal/Highlander Rules|Highlander Rules]] (Session 40):** Identified in the historical [[Campaigns/Sands of Desolation/Other/Painting - Arcana Unleashed|portrait]] at the royal ball; not physically present.

- **[[Campaigns/Sands of Desolation/Session Journal/We Forget Consent|We Forget Consent]] (Session 43):** Damien recounts being raised by Graves after enslavement; Graves is suspected of responsibility for mind-control programming; exact mechanism and involvement unverified.

- **[[Campaigns/Sands of Desolation/Session Journal/The Meetings Keep Dragon On|The Meetings Keep Dragon On]] (Session 45):** Attends the summit physically while concealing himself among the crowd; privately beckons Damien.

- **[[Campaigns/Sands of Desolation/Session Journal/Perserverance|Perserverance]] (Session 46):** Demands his son back, calls Arthur something resembling a virus, and shoots off the shared body’s leg and extracts Arthur with a device driven into its chest, leaving Arthur believed dead at the time; Damien later reports all three alive in S89. Temporarily paralyzed at an uncertain point, he departs with the twin-headed dragon. Last observed at Helm; destination unknown.


- **[[Campaigns/Sands of Desolation/Session Journal/Lore Galore|Lore Galore]] (Session 52):** Narci recognizes the Pirate King’s name as Graves Hellborne when asked about him and the two-headed dragon (A12 01:56–01:57). She offers no confirmed motive or whereabouts.

> [!warning]- December 29 — family and separate influence (restricted)
> Emily relays Zayn’s account of Graves as a loving father who gave up piracy for his children; she attributes his daughter’s paralysis to him but does not know the circumstances. Zayn regards Graves’s present behavior as abnormal even accounting for Hostility. Prior [[Campaigns/Sands of Desolation/Session Journal/The Weight of a Mantle|Session 91.5]] clarification distinguishes a separate spell and proposed clarity cube from the mantle effects; the cube has not been used. Emily theorizes that Sylas conditioned Graves using a similar trigger-word method to the trio. She says Graves discouraged her characters from talking to Zayn and suggested fetching Sylas; she suspects Sylas is nearby but has not seen him. Do not establish the culprit, an identical spell, presence/location, exact injury or mechanism. Oni form is observed, but exact supernatural type is a Wiley question.
>
> Source: [[Reconstruction/Sands of Desolation/Production Supplemental Updates/2026-12-29 - Lore and Theory Evidence Supplement|December 29 evidence supplement]].

## Additional Details

> [!warning]- Private audience — Session 15.5
> **[[Campaigns/Sands of Desolation/Session Journal/A Nice Chat with the Pirate King|A Nice Chat with the Pirate King]] — Weary’s private audience:** [[Campaigns/Sands of Desolation/Session Journal/A Nice Chat with the Pirate King|A Nice Chat with the Pirate King]] records Graves recognizing an existing curse on Weary, later identified as Grayson’s 24-hour die-reversal curse and describing the Necrotic Spires as the result of a warlock’s use of an **uncorrupted living soul**, which Graves said could no longer be undone. He also reported worsening seas, nocturnal undead, golems gathering bodies, and action by the Dominion and Sirvanna. These are **Graves’s claims**, not independently verified explanations. Weary, using Truesight, recognized Graves’s hidden apparatus as life support; Graves did not say so, and no purpose beyond that observed function is established.

Spore remains documented here, not as a separate creature profile. Damascus remains a provisional leader in the Phantom Blades note.


> [!warning]- ✧ Out-of-Character Knowledge
> *Player-only information. Record the source of each revelation and do not treat it as party knowledge.*

> [!warning]- ✧ Private observation — Session 15
> A temporary 60-foot [[The Wanderer's Guide to the Multiverse/Dictionary/Truesight|Truesight]] effect allows [[Campaigns/Sands of Desolation/The Party/Weary|Weary]] to see beyond Graves' outward illusion: scars, tubing containing reddish liquid, mechanical apparatus, and concealed weapons. Graves notices the reaction and gives a subtle acknowledgment. **Only Weary is confirmed to have seen these details.** In his private Session 15.5 audience he recognized it as life support, but Graves did not confirm this aloud; the condition it sustains and other functions remain unknown.

> [!warning]- ✧ Arcana Unleashed — retrospective artwork and lore
> The Pirate King is named in the Session 40 portrait. Later OOC dialogue describes an illusion concealing his cybernetic appearance; extent and timing of changes remain uncertain. Earlier private observations remain separately sourced.
> Source: [[Reconstruction/Sands of Desolation/Batch Records/Batch 12 - Reconstruction Record#Source 05|supplemental evidence]].
>
> The historical artwork is displayed in the overview.
>
> **Later cybernetic appearance (OOC)**
> ![[z_Assets/Sands of Desolation/Graves Hellborne (Cybernetic Form).png|240]]

> [!note]- Private character knowledge / reconstruction context
> [[A Voice in the Void]] (80.5): Arthur hears Graves worry about his boys and insist on seeing his son. Graves later apologizes to Arthur for forcibly separating him from Damien and Soren. The exact timing and relationship details remain unestablished; this does not establish a new public attitude or parentage.

> [!warning]- Private family and procedure evidence (The Unforgetting)
> Emily reports that Damien’s earlier Omnomicon inquiry names two deceased wives: [[Sanica Priest]], who reportedly died without children, and [[Evangeline Tempest]], who reportedly had a son and daughter and died of an unknown disease. These are reported research findings, not general party knowledge. In Soren’s visions Graves comforts a stricken youth, argues with Zayn, pulls a lever during a soul-transfer procedure, receives an angry reaction from the mother, and later grieves after her departure. Exact identities, chronology and purpose remain unknown. See [[Graves Wives Shared Identity Theory]] and [[Trio Origin Theory]].

> [!warning]- Stage 2 — restricted supplemental evidence
> December 1 retrospective conversation attributes both Zayn's and Graves’s cybernetic modifications to Zayn’s work. The contributor tentatively describes substantial bodily replacements and fluids used to enhance him. Graves conceals the changes by illusion; Weary’s private Truesight observations remain separately sourced. Do not infer exact anatomy, the purpose of every part, or combat mechanics. The Bane analogy is a player comparison, not in-world lore.

> [!warning]- Restricted character knowledge / retrospective evidence
> Graves’s claim about a living, uncorrupted soul used to raise the spires is testimony. Weary privately knew Warrick performed the ritual but did not disclose this to Graves; the soul’s identity is not established. 
>
> The later Arthur-only encounter and December 14 supplemental account are retained in [[Reconstruction/Sands of Desolation/Grand Campaign Review/Private Encounter - The Trio in the Pirate Kingdom|Private Encounter — The Trio in the Pirate Kingdom]]. Graves’s apology, restrictions, and reported family connections remain private; no new public status/location, precise parentage, or inferred mechanics. His former wives and the procedure in Soren’s visions remain distinct from public-facing relationships.

> [!note]- Soren’s paternal identification (restricted)
> In S50 Soren privately describes his father’s attack and seeks the Pirate King’s death. In the S86.5 visions Graves behaves paternally; neither account proves biological parentage or identifies which son Graves demanded in S46. Public S66 evidence establishes the brothers’ declared opposition to Graves. Preserve separate wife profiles and the existing restricted account.

> [!note]- Legacy alignment (OOC)
> Prior recorded alignment: **Unaligned**. Independent confirmation was not located in the in-scope evidence review; current alignment metadata is Unknown. The prior value is retained here for provenance, not established canon.

> [!warning]- Session 91 — Chosen identity and protection (OOC)
> Wiley confirms Graves is Hostility’s Chosen and his historical membership in [[Arcana Unleashed]] affords protection. Emily confirms the current Chosen must be defeated in a prescribed one-on-one fight to the death by any successor. No direct confrontation, new Graves sighting, or change to present-day Arcana Unleashed membership is established.
>
> *Source: [[Reconstruction/Sands of Desolation/Live Session Records/Session 91 - Reconstruction Record|Session 91 reconstruction record]].*

> [!warning]- December preliminary one-shot report (OOC)
> Emily reports Zayn-related revelations that Graves used to cook evening meals for Arcana Unleashed. In the private one-shot, Damien sat at dinner; Graves said he prepared the meal himself and was reportedly found through checks to have been crying, believing his son and daughter had left the kingdom because he could not find them. Emily suspects Sylas may be influencing or controlling Graves. These are preliminary player reports: the relationship identities, actual form of influence, reliability and chronology remain unresolved. No change to alignment, attitude or the previously established Chosen title. [[Reconstruction/Sands of Desolation/Sources/DM & Player Clarifications/2026-12 - Emily Preliminary One-Shot Texts.txt|Emily’s preliminary one-shot texts]].

> [!warning]- Session 91.5 — mantle influence and possible separate conditioning (restricted)
> In [[Campaigns/Sands of Desolation/Session Journal/The Weight of a Mantle|The Weight of a Mantle (Session 91.5)]], [[Worlds/Astodan/People/Zayn Elrash|Zayn]] identifies Graves as Chosen of [[Worlds/Astodan/People/Hostility|Hostility]], describes mantle-linked compulsion, and suspects another cause for his departure from his former self. He calls Graves his brother figuratively and regrets leaving him. His earlier testimony about the adventuring days is consistent with the preliminary report that Graves cooked the group’s meals; the private dinner and reported crying are separate reported details with no secure scene placement.
>
> Emily’s revised estimate is that Graves has held [[Worlds/Astodan/People/Hostility|Hostility]] for **100+ years**, pending verification. She says mantle effects reverse when relinquished, as illustrated by [[Worlds/Astodan/People/Zayn Elrash|Zayn]]; this does not establish that Graves will relinquish his title or be absolved of past actions. She suspects a distinct spell in addition to Hostility; earlier hypothesized involvement by [[Worlds/Astodan/People/Sylas|Sylas]] and the proposed chain of conditioning to the boys are unresolved. Zayn gives [[Campaigns/Sands of Desolation/Other/Damien Castellanos|Damien]] an unnamed clear cube to place in Graves’s mouth after subduing him. The intended effect, clarified by Emily, is to shut out every other voice in Graves’s head and give him clarity of mind. Whether this will suppress or undo a spell, affect the mantle, or have permanent results is unknown; no use or cure is reported. Do not change Graves’s attitude, alignment, public location/status, Chosen title, combat mechanics or parentage.
>
> *Sources: [[Campaigns/Sands of Desolation/Session Journal/The Weight of a Mantle|The Weight of a Mantle (Session 91.5)]]; [[Reconstruction/Sands of Desolation/Sources/DM & Player Clarifications/2026-12-29 - Emily Session 91.5 Follow-Up.txt|Emily’s December 29 follow-up]]; [[Reconstruction/Sands of Desolation/Sources/DM & Player Clarifications/2026-12 - Emily Preliminary One-Shot Texts.txt|Emily’s preliminary one-shot texts]].*
