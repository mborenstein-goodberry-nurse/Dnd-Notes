---
type: Creature
subtype: NPC
date: 11-18-2026
world: Astodan
campaigns:
- Sands of Desolation
status: Dead
statusAsOf: '[[Reconstruction/Sands of Desolation/Sources/DM & Player Clarifications/2026-12-27 - Post-Review Owner Relay|DM confirmation — 12-24-2026]]'
attitude: Helpful
location: '[[Gaia''s Cradle]]'
home: null
origin: null
affiliations: []
relations:
- person: '[[Bastion]]'
  type: Ally; grants sight within the Bauble
  certainty: Confirmed (Session 52)
- person: '[[Worlds/Astodan/People/Bane|Bane]]'
  type: Former apparent co-guardian; allegiance uncertain after S57
  certainty: Confirmed (Session 52)
- person: '[[Worlds/Astodan/People/Vigor|Vigor]]'
  type: Divine patron; Creator served as Chosen
  certainty: Confirmed (S52; servant in S19)
- person: '[[Worlds/Astodan/People/Warrick|Warrick]]'
  type: Pupil; successor as Chosen of Vigor (OOC)
  certainty: Mentorship and S57 intent established; title confirmed by Wiley Dec 24, OOC
- person: '[[Worlds/Astodan/People/Skeletor|Skeletor]]'
  type: Adversary who grievously wounded her and stole the orb
  certainty: Observed S57; name retrospectively identified
- person: '[[Campaigns/Sands of Desolation/The Party/Caspian|Caspian]]'
  type: Guide she assigned to the Shadowfell expedition
  certainty: S63 observed; no continuing employment or formal affiliation
aliases: []
summary: 'Blind monk and shaman; former Chosen of Vigor and mentor to Warrick. Death confirmed by Wiley on December 24 (OOC).'
portrait: null
tags: []
---
# Narci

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

Narci was a **blind monk and shaman**, the former Chosen of [[Vigor]]. Calm, reflective and advisory, she guides others through personal uncertainty and can restore memories, though not necessarily a missing soul. Trained by her predecessor, she is bound to the continent and ordinarily acts as protector and guide within the limits of her divine role. [[Bastion]] grants her sight within [[The Bauble]]. Warrick reports that her mentorship helped him change and that she is helping Wonder. She was stabilized and regained consciousness after grievous injury during the theft of the orb from the [[Tree of Life]] and intended to pass her mantle to [[Warrick]]. Wiley later confirmed her death and Warrick’s succession out of character; the exact in-world death and transfer dates are unknown. She also directs the Shadowfell expedition against the Fox and communicates with the adventurers through an illusory firefly. The limits of that remote communication are unknown.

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


- **[[Travel & Lore for Weary]] (Session 19):** The party found Narci's retreat through magically unusual woodland, after encountering her attendant [[Warrick]]. Narci placed a hand on Isabelle's forehead and restored **some of her missing memories**, while emphasizing that she was still not whole. She discussed Amorpha's troubling dreams, choices and stealing, and spoke with Thornwick about change and his son. She explained two routes toward the [[Luciferian Caldera]]: a dangerous exposed approach frequented by fiends and corrupted travelers, and a tunnel that was presently passable but could collapse or injure the travelers. She said she would need to consult Vigor before helping further. The visitors experienced a brief meeting while **many hours passed outside the grove**; the cause of this difference was not confirmed.

- **[[Lore Galore]] (Session 52):** Reunites with the party at the Bauble and escorts them to [[Gaia's Cradle]]. Explains the orb's ancient utility function and postwar recovery as inherited knowledge (A12, 01:26-01:29), identifies herself as a Chosen and explains the limits on intervention (01:31-01:37). She has been trained by her predecessor, is bound to the continent, and expresses concern over the lack of suitable replacements for some Chosen. She shares what she knows of the Fox and the crisis but explicitly lacks several answers. The siege interrupts the meeting.


- **[[Lore Galore]] (Session 52):** Identifies [[Worlds/Astodan/People/Bane|Bane]] as a guardian alongside Bastion. A12 01:51–01:52.

- **[[Let us Battle!]] (Session 53):** Uses Tree Stride to transport the party to the northern wall of [[Gaia's Cradle]], then returns to coordinate the east and west gate defenses.

- **[[The Gay Clicker]] (Session 57):** Grievously wounded when the orb is stolen, but stabilized and healed. Explains her conclusion that the guardians were protecting the orb halves from the undead. Writes to Warrick intending to pass her mantle; no succession occurs.

- **[[We Go Under Mourn]] (Session 63):** Has scars and traces of necrosis following her injuries; recovering. Tasks Shadowfell expedition with severing planar connection, provides emergency Beaconer Plant and guide. Original portal closes early; communicates through illusory firefly. Defers question about Arcana Unleashed.

## Additional Details

**Known service:** Narci explicitly described herself as a servant of Vigor. This statement was available to the party in Session 19; the nature and extent of her divine authority were not explained to them until Session 52.

**Limits of aid:** She restored *memories*, not Isabelle's missing soul. Further assistance was offered as a possibility, not completed or guaranteed.

**The grove:** Trees seemed to move or thicken, magic could be sensed nearby, and time passed strangely during the visit. The evidence does not establish which phenomena Narci personally caused or controlled.

> [!warning]- ✧ Out-of-Character Knowledge
> *Player-only information. Record the source of each revelation and do not treat it as party knowledge.*
> **Retrospective revelation — Vigor's Chosen:** Following the Session 21 reconstruction, the player confirmed with other campaign recollections that **Narci is Vigor's Chosen**, the blind female monk described in the pantheon's hierarchy. This is **retrospective player knowledge**, not an identity established to the party in [[Travel & Lore for Weary]]. Keep the full Chosen role out of Session 19's narrative; Session 52 now supplies in-character corroboration. The original retrospective testimony remains preserved.

> [!warning]- Session 91 — succession context (OOC)
> Emily explains Vigor’s mentor/mentee succession through a nonlethal duel. Her response to Mason’s inference regarding Narci training Warrick is suggestive, but the existing Session 57 letter already establishes intent to pass her mantle. No evidence a qualifying duel or transfer has occurred.
>
> *Source: [[Reconstruction/Sands of Desolation/Live Session Records/Session 91 - Reconstruction Record|Session 91 reconstruction record]].*

> [!warning]- December 24 DM confirmation — death and succession (OOC)
> Wiley: “Merry Christmas Eve, did you know narsay is dead and Warrick holds the chosen of vigor title now?” In follow-up he states her death had been alluded to and that the wound was fatal. This supersedes the prior current Alive status, not the S57 witnessed stabilization, regained consciousness or later recorded guidance. The actual death date, place and transfer circumstances remain unestablished; no duel or posthumous manifestation inferred. Mason interprets the unrelated remark about losing another as a celebrity joke, not another NPC death. The party’s knowledge of the death and succession is not established. Last known location retained as historical whereabouts. [[Reconstruction/Sands of Desolation/Sources/DM & Player Clarifications/2026-12-27 - Post-Review Owner Relay|December 27 owner-relayed clarifications]].
