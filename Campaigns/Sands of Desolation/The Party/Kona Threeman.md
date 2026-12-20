---
type: Creature
subtype: PC
date: 12-03-2026
campaign: Sands of Desolation
world: Astodan
summary: Kobold Bard / Cleric; rescues his brothers Kris and Kaleb, then dies in Helm in Session 47. Corpse reanimated by
  Jonks; PC remains dead.
status: Dead
aliases: []
tags: []
attitude: Unknown
alignment: Unknown
statusAsOf: '[[Campaigns/Sands of Desolation/Session Journal/Zach Dies Again|Zach Dies Again]]'
player: Zach
race: '[[The Wanderer''s Guide to the Multiverse/Races/Kobold|Kobold]]'
class:
- '[[The Wanderer''s Guide to the Multiverse/Classes/Bard/Bard|Bard]]'
- '[[The Wanderer''s Guide to the Multiverse/Classes/Cleric/Cleric|Cleric]]'
subclass:
- '[[The Wanderer''s Guide to the Multiverse/Classes/Bard/College of Glamour|College of Glamour]]'
- '[[The Wanderer''s Guide to the Multiverse/Classes/Cleric/Order Domain|Order Domain]]'
level: 14
startingLevel: 13
home: null
location: '[[Worlds/Astodan/Places/Helm|Helm]]'
affiliations: []
relations:
- person: '[[Worlds/Astodan/People/Kris|Kris]]'
  type: Brother
  certainty: Confirmed (Session 40 notes)
- person: '[[Worlds/Astodan/People/Kaleb|Kaleb]]'
  type: Brother
  certainty: Confirmed (December 4–5 clarification)
- person: '[[Worlds/Astodan/People/Bahamut|Bahamut]]'
  type: Deity
  certainty: Confirmed Session 44
- person: '[[Campaigns/Sands of Desolation/The Party/Isabelle|Isabelle]]'
  type: Political ally and fellow adventurer
  certainty: S43–45 support for the Sirvana reunification effort; no formal House membership
image: null
---

# Kona Threeman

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
> **Player:** `VIEW[{player}]`
>
> **Race:** `=this.race`
>
> **Class:** `$= (() => { function formatPartyClass(character) { const list = value => value == null ? [] : (Array.isArray(value) || dv.isArray(value)) ? Array.from(value) : [value]; const text = value => value == null ? "" : typeof value.markdown === "function" ? value.markdown() : String(value).trim(); const present = value => { const s = text(value); return s !== "" && s.toLowerCase() !== "null"; }; const knownSubclass = value => present(value) && text(value).toLowerCase() !== "unknown"; const classes = list(character.class); const subclasses = list(character.subclass); const classText = classes.filter(present).map(text).join("; "); const subclassText = subclasses.filter(knownSubclass).map(text).join("; "); if (!classText) return subclassText ? "Subclass: " + subclassText : "-"; if (!subclassText) return classText; if (classes.length === subclasses.length && classes.every(present)) { return classes.map((value, i) => text(value) + (knownSubclass(subclasses[i]) ? " (" + text(subclasses[i]) + ")" : "")).join("; "); } return classText + " (Subclasses: " + subclassText + ")"; } return formatPartyClass(dv.current()); })()`
>
> **Level:** `VIEW[{level}]`
>
> **Status:** `INPUT[inlineSelect(option(Active), option(Away), option(Departed), option(Retired), option(Missing), option(Presumed Dead), option(Dead), option(Player Departed), option(Unknown)):status]`
>
> **Home:** `=this.home`
>
> **Last Known Location:** `=this.location`
>
> **Aliases:** `INPUT[inlineList:aliases]`

## Description


A kobold with French mannerisms and a habit of smoking (player recollection). He investigates the disappearance of a brother and is concerned about living conditions in Sirvana. He is a College of Glamour Bard and Order Domain Cleric; the class-level split is unknown.

## Background & History

Kona investigated his missing brothers and the Mechanical Wonders in Sirvana, voicing distrust of government and concern for living conditions (S37). Both [[Worlds/Astodan/People/Kris|Kris]] and [[Worlds/Astodan/People/Kaleb|Kaleb]] were rescued from captivity at the ball; Kris was probably the principal focus. A Banshee’s Wail caused Kris’s loss of nine years (Wiley clarification), but responsibility and the guild’s involvement are unproved. Kyle in the S38 vision is not established as Kaleb.

## Personality & Motivations

- **Family:** Sought to find and free his brothers.
- **Public welfare:** Opposed harsh living conditions and participated in unrest.
- **Political reform:** Supported [[Campaigns/Sands of Desolation/The Party/Isabelle|Isabelle]] and her reunification effort; prepared House Veldrama pamphlets, not proof of house membership.
- **Faith:** Devoted to [[Worlds/Astodan/People/Bahamut|Bahamut]]; Guile’s apparent S43 communication and his subsequent sense of clarity are not evidence of conversion or a confirmed causal relationship.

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



- **[[Campaigns/Sands of Desolation/Session Journal/Duality of Mason|Duality of Mason]] (Session 37):** Encounters the company in the industrial center, identifies a necromancy-associated alloy and joins the party; performs at a tavern and returns to the unrest.

- **[[Campaigns/Sands of Desolation/Session Journal/Burn that shit|Burn that shit]] (Session 38):** Uses an ability recorded as Order’s Demand during the riot. Experiences a vision involving Greymont, Kris, Kyle and the Heralds of Draconia during [[Campaigns/Sands of Desolation/The Party/Noisy Owlbear|Owlbear]]’s burial.

- **[[Campaigns/Sands of Desolation/Session Journal/Highlander Rules|Highlander Rules]] (Session 40):** Recognizes his brother [[Worlds/Astodan/People/Kris|Kris]] performing at the ball, takes over the performance and extracts Kris to the cart with [[The Wanderer's Guide to the Multiverse/Spells/Dimension Door|Dimension Door]].

- **[[Campaigns/Sands of Desolation/Session Journal/We Invent Consent|We Invent Consent]] (Session 42):** Kris reports nine years taken from him and forced performances for the king. Kona examines him with Medicine but fails the Arcana check. Wiley confirms the cause was a Banshee’s Wail and known to the party.

- **Session 40 supplemental clarification:** Both [[Worlds/Astodan/People/Kris|Kris]] and [[Worlds/Astodan/People/Kaleb|Kaleb]] were captive at the ball and rescued together. Kris was probably the primary focus of Kona’s search.

- **[[Campaigns/Sands of Desolation/Session Journal/We Forget Consent|We Forget Consent]] (Session 43):** Apparent communication from [[Worlds/Astodan/People/Guile|Guile]]; content unrecovered. Later feels mentally lighter and clearer, with no established causal connection.

- **[[Campaigns/Sands of Desolation/Session Journal/Touching Kona's Wood|Touching Kona's Wood]] (Session 44):** Extracts strange [[Campaigns/Sands of Desolation/Other/Pink Resin|Pink Resin]] and identifies a higher-level Message effect. Creates 200 [[Worlds/Astodan/Organizations/House Veldrama|House Veldrama]] pamphlets; delays distribution at Isabelle’s request. Spends the Omnomicon’s five charges on Waveland. His Order Domain and devotion to [[Worlds/Astodan/People/Bahamut|Bahamut]] are confirmed.

- **[[Campaigns/Sands of Desolation/Session Journal/Perserverance|Perserverance]] (Session 46):** Attendance tentatively recalled only; no further individual actions established.

- **[[Campaigns/Sands of Desolation/Session Journal/Zach Dies Again|Zach Dies Again]] (Session 47):** Guards mistakenly blame him for a demon summoned by [[Campaigns/Sands of Desolation/The Party/Jonks|Jonks]]. A paladin kills him with a single smite while he has four exhaustion levels. Jonks reanimates the corpse as a zombie; Kona remains dead as a PC.

- **[[Campaigns/Sands of Desolation/Session Journal/The Whole Burrito|The Whole Burrito]] (Session 49):** The zombie made from his corpse is referred to as JK (variant of the later KJ) and is in the cart at [[Worlds/Astodan/Places/Yomen's Rest|Yomen's Rest]]; this is not a return of Kona as a living character.

- **[[Campaigns/Sands of Desolation/Session Journal/Code Names for Gay Sex|Code Names for Gay Sex]] (Session 50):** KJ (probably Kona Junior, owner recollection; JK’s expansion unknown), the zombie made from Kona’s corpse, is completely consumed by the [[Campaigns/Sands of Desolation/Other/Rejuvenation Engine|Rejuvenation Engine]]. No body remains for reanimation. Kona’s death in Session 47 and final working level 14 remain unchanged.

## Additional Details

### Unique Abilities

**Historical build (OOC):** Kobold Glamour Bard / Order Cleric (confirmed), joining working 13 and final working 14 at S47 under approved Batch 14 convention. Exact levels unknown. Order's Demand recorded S38, Dimension Door S40; Order Domain confirmed S44. Four levels of exhaustion at death S47 are historical conditions, not present statistics.

### Inventory

- [[Campaigns/Sands of Desolation/Other/Pink Resin|Pink Resin]] extracted S44; subsequent sample storage/custody qualified in item and [[Campaigns/Sands of Desolation/Other/Aceso Aid|Aceso Aid]] notes. Spent five Omnomicon charges on Waveland S44; not proof of possession afterward.
- His corpse reanimated as JK/KJ, entirely consumed by the [[Campaigns/Sands of Desolation/Other/Rejuvenation Engine|Rejuvenation Engine]] S50; no body or inventory carried forward by assumption.

> [!warning]- ✧ Out-of-Character Knowledge
> Zach and the player confirm College of Glamour Bard / Order Domain Cleric. Class levels remain unknown; final working level 14 is inferred from the approved Batch 14 shared progression. See [[Reconstruction/Sands of Desolation/Sources/DM & Player Clarifications/2026-12-04 and 05 Batch 12 Supplemental Clarifications|December 4–5 supplemental clarifications]].

**Death boundary:** Helm (S47) is his last location as a living character. No evidence Janus personally ordered the paladin’s killing. KJ/JK designates his reanimated remains, not a new PC, separate NPC or alias of living Kona; complete consumption in S50 did not change Kona’s established death.

> [!note]- Legacy alignment (OOC)
> Prior recorded alignment: **Unaligned**. Independent confirmation was not located in the in-scope evidence review; current alignment metadata is Unknown. The prior value is retained here for provenance, not established canon.
