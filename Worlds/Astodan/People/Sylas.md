---
type: Creature
subtype: NPC
date: 12-06-2026
world: Astodan
campaigns:
- Sands of Desolation
status: Alive
statusAsOf: '[[Campaigns/Sands of Desolation/Session Journal/We Forget Consent|We Forget Consent]]'
attitude: Hostile
location: '[[Worlds/Astodan/Places/The Pit|The Pit]]'
home: null
origin: null
affiliations:
- organization: '[[Worlds/Astodan/Organizations/House Greymont|House Greymont]]'
  role: Head of house / reigning king
  status: Active
  certainty: Confirmed
- organization: '[[Worlds/Astodan/Organizations/Arcana Unleashed|Arcana Unleashed]]'
  role: Historical scientist, armorer, mechanic and supplier
  status: Former / present association unknown
  certainty: Narci testimony (Session 52)
relations:
- person: '[[Campaigns/Sands of Desolation/Other/Damien Castellanos|Damien Castellanos]]'
  type: Individual who reports Sylas made him
  certainty: Damien testimony S52; nature of creation unknown
aliases:
- Sylas Greymont
summary: Reigning king of Sirvana Proper and head of House Greymont; observed in Oni form at the Pit.
portrait: null
tags: []
---

# Sylas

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

According to [[Worlds/Astodan/People/Narci|Narci]], Sylas was a scientist, armorer, mechanic and supplier for [[Worlds/Astodan/Organizations/Arcana Unleashed|Arcana Unleashed]] in the past. The next session’s recap clarifies that this association was already known to some party members but new to Wynn; the original discovery date and precise earlier knowledge holders remain unverified. Damien tells her that Sylas made him; the exact nature of his creation is not explained in this exchange. Narci begins an account linking his rise to power to a suspected assassination but does not finish it; the victim, circumstances and whether Sylas personally committed an assassination remain unverified. His support of Arcana Unleashed is not proof of core membership or an artificer class.

The last established reigning king of Sirvana Proper and head of [[Worlds/Astodan/Organizations/House Greymont|House Greymont]]. During the rescue of [[Campaigns/Sands of Desolation/The Party/Thornwick|Thornwick]], [[Campaigns/Sands of Desolation/The Party/Ozzy|Ozzy]] and Damien observe Sylas in Oni form approaching Thornwick’s axe in the prison equipment room. [[Worlds/Astodan/People/Giles McCreedy|Giles McCreedy]] is surprised by the revelation. At the Helm summit, the party explicitly proposes unseating Sylas. Wiley confirms his title and identifies the prison as [[Worlds/Astodan/Places/The Pit|The Pit]], a laboratory. Its geographic location and Sylas’s exact nature remain uncertain.

The spelling of his surname varies in earlier sources; the Session 52 recording supports Sylas Greymont. The note retains the canonical filename Sylas. The original pre-session worldbuilding (p. 40) also says “Found by Sylas Graymont” under [[Resurgence]]. The intended meaning of “Found” and his relationship to the Resurgence’s named leader, [[Great Prophet Saladin]], are unknown; this is not a confirmed founding, rulership or chronology.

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

- **[[Campaigns/Sands of Desolation/Session Journal/Into Sirvana|Session 35]]:** The travelers learn House Greymont currently rules Sirvana Proper after House Belladonna and hear reports of status-based rituals.
- **[[Campaigns/Sands of Desolation/Session Journal/Highlander Rules|Session 40]]:** Historical Arcana Unleashed portrait seen in Sylas’s ballroom; not proof he was physically present.
- **[[Campaigns/Sands of Desolation/Session Journal/We Invent Consent|Session 42]]:** Greymont forces capture Thornwick. Kris suspects the king had a role in his missing years; this remains testimony, not proof.

- **[[Campaigns/Sands of Desolation/Session Journal/We Forget Consent|We Forget Consent]] (Session 43):** Believed to be the king associated with House Greymont; observed in Oni form during the rescue.

- **[[Campaigns/Sands of Desolation/Session Journal/The Meetings Keep Dragon On|The Meetings Keep Dragon On]] (Session 45):** The party’s stated summit objectives include unseating Sylas; his presence at the summit is not established.


- **[[Campaigns/Sands of Desolation/Session Journal/Lore Galore|Lore Galore]] (Session 52):** Narci describes his historical support of Arcana Unleashed (A12 01:55–01:56). Damien states that Sylas made him. This historical association provides a plausible explanation for the [[Campaigns/Sands of Desolation/Other/Painting - Arcana Unleashed|Arcana Unleashed portrait]] seen at the Session 40 royal ball (player clarification: Sylas’s ballroom). His precise reason for displaying it remains unconfirmed. No physical appearance or new location confirmed.

- **[[Campaigns/Sands of Desolation/Session Journal/Old Friends, New Allies|Session 79]]:** Isabelle returns to Sirvana to address its turmoil. No confirmation that Sylas was unseated, replaced, killed or present accompanies this development.

> [!warning]- December 29 — Resurgence and laboratory context (restricted)
> Original p. 40 “Found by Sylas Graymont” associates him with [[Worlds/Astodan/Places/Resurgence|Resurgence]], which summoned demons/devils and was led by [[Worlds/Astodan/People/Great Prophet Saladin|Great Prophet Saladin]]; wording uncertain. [[Campaigns/Sands of Desolation/Session Journal/The Meetings Keep Dragon On|Session 45]] delegates backed Isabelle at summit proposing his removal; no continuing control inferred. [[Campaigns/Sands of Desolation/Session Journal/Lore Galore|Session 52]] unfinished assassination remark unresolved. Emily remembers [[Campaigns/Sands of Desolation/Other/Damien Castellanos|Damien]]/the trio and [[Campaigns/Sands of Desolation/The Party/Ozzy|Ozzy]] infiltrating [[Worlds/Astodan/Places/The Pit|The Pit]] invisibly; dome-like eyes embedded in the ceiling detached toward disturbances; corridors and rooms contained body parts in jars. [[Campaigns/Sands of Desolation/The Party/Thornwick|Thornwick]] was restrained on a slab with axe separately secured; [[Worlds/Astodan/People/Sylas|Sylas]] appeared in Oni form and threatened to use him in his next project. She recalls freeing a hand and the axe, enabling resistance, but is unclear on the capture, sequence and escape. Preserve [[Campaigns/Sands of Desolation/Session Journal/We Forget Consent|Session 43]]'s established two Wish transports and unknown laboratory geography. Emily characterizes his experiments as humanoid compliance/conditioning; distinguish that from physical augmentation, soul manipulation and Chosen influence. Her belief Sylas did not identify the rescuers is recollection, not established certainty. Emily relays Zayn’s account of Graves as a loving father who gave up piracy for his children; she attributes his daughter’s paralysis to him but does not know the circumstances. Zayn regards Graves’s present behavior as abnormal even accounting for Hostility. Prior [[Campaigns/Sands of Desolation/Session Journal/The Weight of a Mantle|Session 91.5]] clarification distinguishes a separate spell and proposed clarity cube from the mantle effects; the cube has not been used. Emily theorizes that Sylas conditioned Graves using a similar trigger-word method to the trio. She says Graves discouraged her characters from talking to Zayn and suggested fetching Sylas; she suspects Sylas is nearby but has not seen him. Do not establish the culprit, an identical spell, presence/location, exact injury or mechanism. Oni form is observed, but exact supernatural type is a Wiley question. See [[Campaigns/Sands of Desolation/Player Knowledge & Theories/Warrick’s Ritual and the Sovereign Theory|Warrick’s Ritual and the Sovereign Theory]], [[Campaigns/Sands of Desolation/Player Knowledge & Theories/Scorpinox Magical Infrastructure Theory|Scorpinox Magical Infrastructure Theory]].
>
> Source: [[Reconstruction/Sands of Desolation/Production Supplemental Updates/2026-12-29 - Lore and Theory Evidence Supplement|December 29 evidence supplement]].

## Additional Details

*Source: [[Campaigns/Sands of Desolation/Session Journal/We Forget Consent|We Forget Consent]] and Batch 13 player review.*

> [!note]- Private character knowledge / reconstruction context
> [[A Voice in the Void]] (80.5): Zayn tells Arthur that Sylas intervened to save Damien after an accident that nearly killed him and killed a woman. The mechanism, woman’s identity and chronology are not established.

> [!warning]- Session 91.5 — reported trigger-word conditioning (restricted)
> [[Campaigns/Sands of Desolation/Other/Damien Castellanos|Damien]] describes to [[Worlds/Astodan/People/Zayn Elrash|Zayn Elrash]] a trigger-word condition associated with [[Worlds/Astodan/People/Graves Hellborne|Graves]] and Sylas that deprives him of bodily control. Zayn reacts with surprise, saying Sylas proposed such a method and Graves had previously refused it. This is their testimony, not proof of who performed the conditioning. Emily describes the boys as conditioned by Sylas and suspects Graves is also subject to a separate spell; her proposed Sylas → Graves → boys chain remains a theory. The clear cube’s reported intended effect is clarity of mind for Graves by shutting out other voices; no caster, official spell, permanence or effect on the Chosen mantle established. Preserve prior accounts of Sylas making/saving Damien as distinct unresolved evidence.
>
> *Sources: [[Campaigns/Sands of Desolation/Session Journal/The Weight of a Mantle|The Weight of a Mantle (Session 91.5)]]; [[Reconstruction/Sands of Desolation/Sources/DM & Player Clarifications/2026-12-29 - Emily Session 91.5 Follow-Up.txt|Emily’s December 29 follow-up]].*
