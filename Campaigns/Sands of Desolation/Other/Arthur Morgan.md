---
type: Creature
subtype: PC
date: 03-29-2026
campaign: Sands of Desolation
world: Astodan
summary: Changeling paladin extracted and killed in S46; reportedly alive and imprisoned in the Pirate Kingdom as of S89.
status: Missing
aliases:
- Arthur
- Arthur Morgan
tags: []
attitude: Helpful
alignment: Unaligned
statusAsOf: '[[Krack a Lackin]]'
player: Emily
race: '[[Changeling]]'
class: '[[Paladin]]'
subclass: '[[Oath of Redemption]]'
level: 13
startingLevel: 9
home: '[[Sparrow]]'
location: null
affiliations: []
relations:
- person: '[[Damien Castellanos]]'
  type: Formerly shared physical body (Arthur extracted Session 46; believed dead at the time)
  certainty: Confirmed
- person: '[[Soren]]'
  type: Formerly shared physical body (Arthur extracted Session 46; believed dead at the time)
  certainty: Confirmed
- person: '[[Sprout]]'
  type: Former warlock familiar (adopted by Soren after Arthur’s apparent death)
  certainty: Confirmed by player review (Session 34)
- person: '[[Stan Callahan-Morgan]]'
  type: Adoptive father
  certainty: Confirmed
image: '[[z_Assets/Sands of Desolation/Arthur - Character Portrait.png]]'
party: null
sharedBody: '[[Shared Body]]'
---
# Arthur Morgan

> [!fas-infobox] ✧ Party Member Overview
> ```dataviewjs
> const portrait = dv.current().image;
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
>
> **Player:** `VIEW[{player}]`
>
> **Race:** `=this.race`
>
> **Class:** `$= (() => { function formatPartyClass(character) { const list = value => value == null ? [] : (Array.isArray(value) || dv.isArray(value)) ? Array.from(value) : [value]; const text = value => value == null ? "" : typeof value.markdown === "function" ? value.markdown() : String(value).trim(); const present = value => { const s = text(value); return s !== "" && s.toLowerCase() !== "null"; }; const knownSubclass = value => present(value) && text(value).toLowerCase() !== "unknown"; const classes = list(character.class); const subclasses = list(character.subclass); const classText = classes.filter(present).map(text).join("; "); const subclassText = subclasses.filter(knownSubclass).map(text).join("; "); if (!classText) return subclassText ? "Subclass: " + subclassText : "-"; if (!subclassText) return classText; if (classes.length === subclasses.length && classes.every(present)) { return classes.map((value, i) => text(value) + (knownSubclass(subclasses[i]) ? " (" + text(subclasses[i]) + ")" : "")).join("; "); } return classText + " (Subclasses: " + subclassText + ")"; } return formatPartyClass(dv.current()); })()`
>
> **Level:** `VIEW[{level}]`
>
> **Party:** `=this.party`
>
> **Status:** `INPUT[inlineSelect(option(Active), option(Away), option(Departed), option(Retired), option(Missing), option(Presumed Dead), option(Dead), option(Player Departed), option(Unknown)):status]`
>
> **Home:** `=this.home`
>
> **Last Known Location:** `=this.location`
>
> **Aliases:** `INPUT[inlineList:aliases]`

## Description

**Level history (OOC):** Starting level 9; final historical working level **13** at death in Session 46. The metadata records that historical level, not a verified post-awakening build. See [[Shared Body]] for former shared mechanics.

Arthur Morgan was a **changeling paladin who presented as human**, originally from [[Sparrow]]. He has deliberately presented a **disguised appearance** to others; in a private conversation with [[Thornwick]], he explained that people perceived as different had been mistreated. The appearance underneath that disguise has not been securely documented. Arthur and [[Damien Castellanos]] were distinct people sharing the same body, a secret first explicitly discussed with only selected companions. [[Soren]] is documented separately; do not assign a particular scene to him without evidence.

**Historical individual status at Session 46: believed Dead following extraction.** Graves extracted Arthur from the [[Shared Body]]; Damien and Soren survived. **Current status: Missing (S89).** Damien reports Arthur alive and imprisoned with him and Soren in the Pirate Kingdom; precise location and independent confirmation remain unavailable. Helm was the earlier last party-known location. His confirmed ancestry and historical level are retained; independent awakened form and mechanics remain unverified.

## Background & History

Arthur recalled growing up in **Sparrow**, in the care or company of an elderly couple he regarded as family; their exact relationship is unknown. He later concealed his appearance, explaining the decision to Thornwick in [[A Second Session has Hit the Towers|Session 6]]. In a private conversation during [[We Meet the Fox|Session 12]], he trusted [[Diane]] and [[Weary]] with the existence of Damien, who briefly spoke for himself. Why their consciousnesses share a body, and how control is determined, were not explained.

## Personality & Motivations

Arthur has demonstrated **selective trust and guardedness** about matters that could expose him to prejudice or danger. The conversations with Thornwick, Diane, and Weary show a willingness to confide in particular companions rather than the entire party. In conflict he can be direct and forceful; he helped fight the tower's threats. The shared body defeated the Caldera's living mound and was involved in the struggle over Hero's Bane. His red-eyed behavior in [[Into the Fiery Butthole|Session 20]] and possible third presence in [[A Mound of Flesh|Session 21]] must **not** be assigned to Arthur's ordinary personality without confirming who was acting. Self-protection is an evidenced reason for his disguise; a longer-term personal objective has not been clearly established.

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

    // Check whether this Character is the quest giver.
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
    dv.header(2, "Related Quests");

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

- **[[It Begins...]] (Session 1):** Arthur described [[Sparrow]] as his hometown, where he lived with an elderly couple whom he regarded as family. Their precise relationship was not established in the surviving Session 1 notes; this detail comes from the player's retrospective recollection.
- **[[Prison Scheming]] (Session 2.5) to [[Happy Hunger Games!]] (Session 3) — Billy disguise:** Arthur operated as guard **Billy** during the captivity at Ingrail's estate. Wiley recalls Arthur disclosed this disguise only to [[Thornwick]]; exact moment and method remain unclear. This is retrospective history, not evidence that [[Diane]] or [[Weary]] knew during the escape.

- **[[We Give a Celestial a Piss Kink]] (Session 4) — Imprisoned idol:** Arthur joined [[Cain]] in urinating toward the invisible captive and pedestal in the short tower of [[Tower of Icarus]]. The captive was later revealed to be a [[Radiant Idol]].
- **[[A Second Session has Hit the Towers]] (Session 6) — Escape and confidence:** Arthur survived the collapsing bridges; an attempted giant-owl rescue briefly caught his hair. Later, during a private conversation with [[Thornwick]], Arthur admitted that the appearance he presented to others was a **disguise**, adopted after mistreatment of those perceived as different. His concealed appearance was **not revealed** in this conversation, and this admission was not established as shared party knowledge.

- On the road toward [[The Wastes|the Wastes]], Arthur told [[Diane]] and [[Weary]] in private that **Arthur and [[Damien Castellanos|Damien]] were separate consciousnesses sharing one body** and briefly presented Damien. He did not establish how this happened, and only part of the company was trusted with the truth. Earlier aliases (including [[Soren]]) should not be casually conflated into an explained origin.
- The original Session 12 journal retrospectively attributes two missing guild rings to Arthur/[[Damien Castellanos|Damien]]. The surviving session recordings do not independently document the theft or a confession. This remains a **source attribution with uncertain proof**, not an established public allegation.

- **[[A Whole Thang]] (Session 34):** [[Sprout]], his carrot golem warlock familiar, is rediscovered by [[Noisy Owlbear|Owlbear]] in the cart.

- **[[Perserverance]] (Session 46):** Arthur is extracted and believed dead at the time. See [[Shared Body]] for the physical injuries and surviving occupants.

- **[[Quicky Licky Thornwicky]] (Session 78):** Former body destroyed; presumed dead by the traveling party. See the private scene below.

> [!note]- Private character knowledge — Arthur
> Arthur awakens separately in an empty place he recognizes as home, with pale metallic hands. He senses an observer and resolves to find his brothers. The location, nature of his body and individual level remain unknown. This awakening is not established as knowledge of the surviving party.

- **[[All's Well That Ends Well]] (Session 80):** Diane and Weary meet his adoptive father and promise to find and return him if he survives. Sprout is presented to Stan. A radiant octopus appears in the family well; Veldrin suspects Arthur. The party does not know the full explanation.

- **[[Krack a Lackin]] (Session 89):** Damien contacts Diane through her sending stone and reports that Arthur, Damien and Soren are imprisoned in the Pirate Kingdom. Requests rescue and secrecy; no reply to Diane’s follow-up. This is reported survival, not verified individual physical whereabouts.

## Additional Details

**Class build (OOC, Emily, November 2026):** Oath of Redemption paladin. See [[Shared Body]] for historical common experiences and mechanics. The three builds do not establish which person controlled an ambiguous historical scene.

> [!warning]- Out-of-character identity notes
> The campaign note-taker confirmed all three occupants and their shared body are changeling for the character records. Human described Arthur’s earlier disguise, not his true race. Details of his independent awakened form are unverified. Do not retroactively reveal his identity to companions.
> The campaign note-taker confirmed Arthur and Damien sometimes competed for control and have overlapping but not identical histories.
> The player confirmed Soren as the third distinct individual and attacker at the Session 17 settlement; Wiley recalled Soren confessed to Diane, Grayson, Thornwick and Weary. Exact timing and other witnesses remain unverified. See [[Soren]].
> Do not infer details of Arthur’s hidden appearance, purpose of later aliases, or later identity developments from the Session 6 confidence. Evidence: B07, B09–B10 and approved journals.

> [!info]- Earlier character artwork
> ![[z_Assets/Sands of Desolation/Arthur Morgan (2).jpg|240]]
> ![[z_Assets/Sands of Desolation/Arthur Morgan.jpg|360]]

### Unique Abilities

Independent abilities not yet verified.

### Inventory

Independent inventory not yet verified; see [[Shared Body]] for historical equipment.

> [!note]- Private character knowledge / reconstruction context
> Owner confirms the radiant octopus is Arthur; the mechanism and party certainty are unresolved. In [[A Voice in the Void]] (80.5), Arthur intermittently regains consciousness and sensory perception. Zayn says he was recalled to New Phyrexia and is essential to restoring Damien and Soren. Arthur gives false names for his parents; Quoth is tasked to locate them. Graves apologizes for the forced separation. The relation to the S78 awakening and S80 manifestation remains unknown. Party-facing status remained Presumed Dead at that checkpoint; S89 supersedes it with Missing.

> [!warning]- Player theory — The Unforgetting
> Emily’s earlier blue-soul/Xander hypothesis is superseded: she checked with Wiley and confirmed there was no blue soul in the procedure; Soren (red) and Damien (green) entered Xander’s body. Arthur’s origin remains unknown. The later private account establishes Arthur trapped within a war construct and unable to control it, not that he was originally a robot or has a separate permanent body. See [[Trio Origin Theory]] and [[Reconstruction/Sands of Desolation/Grand Campaign Review/Private Encounter - The Trio in the Pirate Kingdom|restricted private encounter]].

> [!warning]- Stage 2 — restricted supplemental evidence
> Latest reported private circumstances: see [[Reconstruction/Sands of Desolation/Grand Campaign Review/Private Encounter - The Trio in the Pirate Kingdom|restricted private encounter]]. The trio share one patron, [[Intrix]], manifesting in three forms; the association is retrospective/restricted, not assumed party knowledge. As of S89 the exact Sending reports all three alive and imprisoned, and the approved status is Missing. The old shared body remains destroyed. Independent post-separation mechanics remain unknown.
