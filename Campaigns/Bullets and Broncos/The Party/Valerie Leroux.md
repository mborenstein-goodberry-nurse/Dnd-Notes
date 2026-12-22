---
type: Creature
subtype: PC
date: 12-04-2026
campaign: Bullets and Broncos
world: Ithredell
player: Lily
race: Dhampir
class: '[[The Wanderer''s Guide to the Multiverse/Classes/Rogue/Rogue|Rogue]]'
subclass: '[[Campaigns/Bullets and Broncos/Other/Homebrew/Gambler Rogue|Gambler]]'
level: null
status: Active
statusAsOf: '[[Campaigns/Bullets and Broncos/Session Journal/Session 24 - A Tournament and an Ominous Prophecy|Session 24]]'
home: '[[Worlds/Ithredell/Places/Splinterwood|Splinterwood]]'
location: null
affiliations:
- organization: '[[Worlds/Ithredell/Organizations/Splinterwood Six|Splinterwood Six]]'
  role: Founding party member
  status: Active
  certainty: Confirmed
relations:
- person: '[[Worlds/Ithredell/People/Camilla Paget|Camilla Paget]]'
  type: Mother
  certainty: Confirmed
- person: '[[Worlds/Ithredell/People/Lance Paget|Lance Paget]]'
  type: Father
  certainty: Confirmed
- person: '[[Worlds/Ithredell/People/Blythe|Blythe]]'
  type: Former traveling partner; betrayed her
  certainty: Confirmed
aliases:
- Valerie
- Valerie Leroux, Returned
- Verene Paget
- Violet
summary: Gambler and original party member, initially a dhampir and later a vampire spawn.
image: null
tags: []
---

# Valerie Leroux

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

A gambler and rogue. Austin’s notes describe her as a dhampir who died and became a vampire; the returned character has a separate source record.


## Background & History

Born Verene Paget in [[Worlds/Ithredell/Places/Flairzthen|Flairzthen]] to [[Worlds/Ithredell/People/Camilla Paget|Camilla Paget]], a tailor who had been unwillingly turned into a vampire, and [[Worlds/Ithredell/People/Lance Paget|Lance Paget]], the mayor’s son. At 19 she met [[Worlds/Ithredell/People/Blythe|Blythe]], a wood elf bard, and left home. Under the name Violet she spent seven years traveling with [[Worlds/Ithredell/People/Blythe|Blythe]], gambling while their music distracted patrons. After a failed scheme against a noble family, [[Worlds/Ithredell/People/Blythe|Blythe]] blamed her and exposed her dhampir heritage. She fled to [[Worlds/Ithredell/Places/Baker's Gulch|Baker’s Gulch]] and settled in [[Worlds/Ithredell/Places/Splinterwood|Splinterwood]] as Valerie Leroux.

## Personality & Motivations

A skilled card player with a history of schemes and a complicated emotional attachment to [[Worlds/Ithredell/People/Blythe|Blythe]]. Her personal plans and prepared speeches are not treated as events.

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

Original member of the five-person party from which the [[Worlds/Ithredell/Organizations/Splinterwood Six|Splinterwood Six]] later emerged. Membership at the time that name was adopted is not established.

**Session 1 — [[Campaigns/Bullets and Broncos/Session Journal/Session 1 - A New Sheriff in Splinterwood|A New Sheriff in Splinterwood]].** Original party member.

**Session 6 — [[Campaigns/Bullets and Broncos/Session Journal/Session 6 - Wind and Downtime|Wind and Downtime]].** Recorded tailoring progress and piano lessons with Austin.

**Session 15 — [[Campaigns/Bullets and Broncos/Session Journal/Session 15 - A Letter to Violet|A Letter to Violet]].** Received [[Worlds/Ithredell/People/Blythe|Blythe]]’s letter asking to make amends; noted a promise to [[Campaigns/Bullets and Broncos/The Party/Rinaldo|Rinaldo]] concerning Pablo.

**Session 18 — [[Campaigns/Bullets and Broncos/Session Journal/Session 18 - Akiko’s Arrival|Akiko’s Arrival]].** Recorded a reply to [[Worlds/Ithredell/People/Blythe|Blythe]] asking to be called Valerie.

**Session 20 — [[Campaigns/Bullets and Broncos/Session Journal/Session 20 - Vampire Ingredients|Vampire Ingredients]].** Vampire abilities and a temporary Barbarian class change recorded. Austin confirms she died and became a vampire; [[Worlds/Ithredell/People/Montgomery Bones|Montgomery Bones]]’s role remains tentative.

**Session 21 — [[Campaigns/Bullets and Broncos/Session Journal/Session 21 - Blythe’s Betrayal|Blythe’s Betrayal]].** Recorded [[Worlds/Ithredell/People/Blythe|Blythe]]’s betrayal of the party.

**Session 22 — [[Campaigns/Bullets and Broncos/Session Journal/Session 22 - Captivity and Bloodlust|Captivity and Bloodlust]].** Returned to [[Campaigns/Bullets and Broncos/Other/Homebrew/Gambler Rogue|Gambler Rogue]]; revised vampire spawn rules recorded.

**Session 23 — [[Campaigns/Bullets and Broncos/Session Journal/Session 23 - Satan’s Pilgrims|Satan’s Pilgrims]].** Akiko apprenticed as a tailor and owed Valerie 55 gp.

**Session 24 — [[Campaigns/Bullets and Broncos/Session Journal/Session 24 - A Tournament and an Ominous Prophecy|A Tournament and an Ominous Prophecy]].** Recorded poker tournament arrangements for Hammer 5.

## Additional Details

> [!note]- OOC — Source and reconstruction scope
> Valerie First 25 Sessions.zip (original Valerie journal) Sessions 1–24; Valerie First 25 Sessions.zip (Backstory); Austin the Kid, Notes and Backstory.md People; Player clarification, 2026-12-05. Later return deferred.
