---
type: Creature
subtype: PC
date: 12-04-2026
campaign: Bullets and Broncos
world: Ithredell
player: Mason
race: '[[The Wanderer''s Guide to the Multiverse/Races/Half-Elf|Half-Elf]]'
class: '[[The Wanderer''s Guide to the Multiverse/Classes/Bard/Bard|Bard]]'
subclass: '[[The Wanderer''s Guide to the Multiverse/Classes/Bard/College of Lore|College of Lore]]'
level: null
status: Active
statusAsOf: '[[Campaigns/Bullets and Broncos/Session Journal/Session 20 - Vampire Ingredients|Session 20]]'
home: '[[Worlds/Ithredell/Places/The Rusty Spigot|The Rusty Spigot]]'
location: null
affiliations:
- organization: '[[Worlds/Ithredell/Organizations/Splinterwood Six|Splinterwood Six]]'
  role: Founding party member
  status: Active
  certainty: Confirmed
relations:
- person: '[[Worlds/Ithredell/People/George Frothingslosh|George Frothingslosh]]'
  type: Father
  certainty: Confirmed
- person: '[[Worlds/Ithredell/People/Winnifred Frothingslosh|Winnifred Frothingslosh]]'
  type: Mother
  certainty: Confirmed
- person: '[[Worlds/Ithredell/People/Pablo Frothingslosh|Pablo Frothingslosh]]'
  type: Brother
  certainty: Confirmed
- person: '[[Worlds/Ithredell/People/Tyra Frothingslosh|Tyra Frothingslosh]]'
  type: Sister
  certainty: Confirmed
- person: '[[Worlds/Ithredell/People/Sheriff Patt|Sheriff Patt]]'
  type: Benefactor and romantic interest
  certainty: Confirmed
- person: '[[Worlds/Ithredell/People/Uniqua Nash|Uniqua Nash]]'
  type: General manager
  certainty: Confirmed
- person: '[[Worlds/Ithredell/People/Tasha Rae|Tasha Rae]]'
  type: Former early employee (current role unknown)
  certainty: Confirmed
- person: '[[Worlds/Ithredell/People/Sunbelle|Sunbelle]]'
  type: Employee
  certainty: Confirmed
aliases:
- Austin
- Austin Frothingslosh
- Austin (the Kid) Frothingslosh
summary: Half-elven Lore Bard and proprietor of the Rusty Spigot.
image: null
tags: []
---

# Austin the Kid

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

Austin Frothingslosh is a half-elven man with neatly groomed brown hair, a handlebar mustache, short beard and blue eyes. He favors a formal vest, tie and clean clothing, carrying a rapier, firearm and pocket watch. His manner is meticulously professional.

## Background & History

The youngest child of George and [[Worlds/Ithredell/People/Winnifred Frothingslosh|Winnifred Frothingslosh]], Austin struggled with his father’s expectations of engineering excellence despite his talent for music and storytelling. His siblings [[Worlds/Ithredell/People/Pablo Frothingslosh|Pablo Frothingslosh]] and [[Worlds/Ithredell/People/Tyra Frothingslosh|Tyra Frothingslosh]] supported him. Pablo arranged work at the Seven Stars, and after Winnifred’s death George apologized for his pressure and supported Austin’s decision to pursue bartending.

Accepted into engineering college at 16, he received an early Storm Typhoon from his father. He later left the academic path to pursue bartending. Austin left for a western frontier town, but bandits attacked his train. He escaped into the desert and reached [[Worlds/Ithredell/Places/Splinterwood|Splinterwood]], where [[Worlds/Ithredell/People/Sheriff Patt|Sheriff Patt]] helped him recover, provided a horse named Dusty and challenged him to restore the abandoned [[Worlds/Ithredell/Places/The Rusty Spigot|Rusty Spigot]]. He rebuilt it, eventually hiring [[Worlds/Ithredell/People/Uniqua Nash|Uniqua Nash]] and [[Worlds/Ithredell/People/Tasha Rae|Tasha Rae]]. Patt’s murder by the [[Worlds/Ithredell/Organizations/Mad Dog Gang|Mad Dog Gang]] devastated him before the campaign began.

## Personality & Motivations

He takes pride in hospitality, cleanliness, music and building a sustainable business. His father’s discipline left him reserved beneath his professional presentation; the tavern and the people of [[Worlds/Ithredell/Places/Splinterwood|Splinterwood]] became central to his ambitions.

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

**Session 1 — [[Campaigns/Bullets and Broncos/Session Journal/Session 1 - A New Sheriff in Splinterwood|A New Sheriff in Splinterwood]].** Joined the original party to pursue [[Worlds/Ithredell/People/Steely Dan|Steely Dan]] after the robbery of the general store; received 60 gp.

**Session 3 — [[Campaigns/Bullets and Broncos/Session Journal/Session 3 - The Goblin Mines|The Goblin Mines]].** Accepted [[Worlds/Ithredell/People/Atticus Dren|Atticus Dren]]’s delivery for [[Worlds/Ithredell/People/Joseph Smith|Joseph Smith]].

**Session 6 — [[Campaigns/Bullets and Broncos/Session Journal/Session 6 - Wind and Downtime|Wind and Downtime]].** Valerie records learning piano with Austin.

**Session 20 — [[Campaigns/Bullets and Broncos/Session Journal/Session 20 - Vampire Ingredients|Vampire Ingredients]].** Recorded the ingredient list and vampire-related investigation.

**Unassigned:** Received Nelly’s treasure map, a commission for ankheg chitin, and described a runaway train and petrification incident. See the reconstruction ledger for boundaries.

## Additional Details

> [!note]- OOC — Source and reconstruction scope
> Austin the Kid, Notes and Backstory.md (character profile, rewritten backstory text and journal; Austin The Kid Rewritten Backstory.pdf (text cross-check)); Player clarification, 2026-12-05
