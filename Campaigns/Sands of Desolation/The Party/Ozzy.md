---
type: Creature
subtype: PC
date: 03-29-2026
campaign: Sands of Desolation
world: Astodan
summary: White-and-blue-skinned tiefling rogue with a history of theft and covert activity; former employee of Zorth.
status: Active
aliases:
- Ozzy
tags: []
attitude: Mixed
alignment: Unaligned
statusAsOf: '[[Quicky Licky Thornwicky]]'
player: Vanessa
race: '[[Tiefling]]'
class: '[[Rogue]]'
subclass: null
level: 17
startingLevel: 13
home: null
location: '[[Shadowfell (Astodan)]]'
affiliations: []
relations:
- person: '[[Zorth]]'
  type: Former employer
  certainty: Confirmed
image: null
party: Shadowfell
---
# Ozzy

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

A mostly white- and blue-skinned [[Tiefling]] and [[Rogue]], played by Vanessa. Her subclass is unknown. She is skilled at covert entry and opening locks, and has recovered several magical objects during the Shadowfell expedition.

## Background & History

Ozzy joined the company in Sirvana after being chased from a shop for stealing. [[Zorth]] recognizes her as a former employee; a memory orb revealed earlier thefts, including from the Griffin Empire. She helped Damien rescue Thornwick from the Pit using Wish spells. A draw of Void from the Deck of Many Things later cost her soul; she returned through an exchange involving Gork's soul, with the precise mechanism and counterparty unknown.

## Personality & Motivations

Ozzy frequently pursues valuables and opportunities for covert activity, sometimes concealing acquisitions from her companions. She also helps companions in danger, notably participating in Thornwick's rescue. Her interactions suggest a willingness to act independently and take risks; her broader personal goals remain unclear.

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




- **[[Into Sirvana]] (Session 35):** Joins the party after being chased from a shop for stealing. Drinks rat poison with [[The Hellton|the Hellton]] tavern owner without apparent ill effect; discovers hidden passages likely beneath the keep.

- **[[Death of a Wanderer]] (Session 36):** Pulls the [[The Hemisphere of Gideon|joined orb]] away from [[Noisy Owlbear|Owlbear]] using a tarp, recovers unspecified belongings after his death, attempts to steal a library orb and kills a guard during the fire. Recovery of the library orb is unknown.

- **[[Duality of Mason]] (Session 37):** Encourages rioters to arm themselves, helps with the cart and steals tavern coins.

- **[[Burn that shit]] (Session 38):** Throws an incendiary flask at the gate and later gains control of a duplicate during Wild Magic.

- **[[Highlander Rules]] (Session 40):** Takes a priest’s token or amulet; confrontation with [[Diane]] escalates into a commotion.

- **[[We Invent Consent]] (Session 42):** Engages in unspecified covert activity with [[Arthur Morgan|Arthur]].

- **[[We Forget Consent]] (Session 43):** Infiltrates the prison with Damien and frees Thornwick with two Wish spells. Zorth recognizes her as a former employee; the memory orb reveals prior thefts, including from the Griffin Empire. Zorth’s employee dies and the orb is destroyed; mechanism unclear.

- **Batch 13 clarification:** The Session 43 rescue took place at [[The Pit]], a laboratory. Emily’s further account remains pending.

- **[[Zach Dies Again]] (Session 47):** Draws Void from the [[Campaigns/Sands of Desolation/Other/Deck of Many Things|Deck of Many Things]] and returns at the cost of [[Gork]]’s soul; the counterparty and exchange mechanics remain unknown.

- **[[When you mess with the Bean]] (Session 48):** Recorded in initiative during the Avatar of Death encounter.

- **[[The Whole Burrito]] (Session 49):** Explores [[Renline]] with Soren, intending to pickpocket. [[Zorth]] seeks information about her whereabouts from Jonks; disclosure unlikely.

- **[[Lore Galore]] (Session 52):** Asks [[Frank Hardwell]] about custom daggers; declines a favor-based commission for now. Applies burn cream to [[Gork]] and later removes the cloth after the recommended duration has been exceeded; the effect on his body remains unknown. See [[Restore Gork]]. Travels with the party into [[The Bauble]].

- **[[The Battle Rages On]] (Session 54):** Destroys a siege tower in the northern assault, then joins the east-gate defense.

- **[[Thornwick Fingered Gideon... TO DEATH!!!]] (Session 56):** Likely present at the final battle (DM recollection); individual actions unknown.

- **[[The Gay Clicker]] (Session 57):** Assigned to the Shadowfell party at the formal split; all characters advance to **level 16**.

- **[[The Gay Clicker]] (Session 57):** Takes Narci’s letter to Warrick and learns of her proposed mantle transfer. No transfer yet.

- **[[The Shadows Loom]] (Session 64):** Secretly takes large dull gem from abandoned cart, likely the orb examined next session.

- **[[Castlevania]] (Session 65):** Frail examines her [[Raven Queen's Orb]]; she receives the [[Blue Crystal Dragon Whistle]], gives Thornwick the full soul gem, and probably takes five unidentified scrolls. Orb custody afterward is unclear.

- **[[Rest in Embers]] (Session 67):** Follows Wynn unseen, observes protective runes on his home, takes a family portrait and asks Tessa about Wynn’s banishment without learning the reason.

- **[[Quicky Licky Thornwicky]] (Session 78):** Shadowfell party advancement to **Level 17** is confirmed in the opening recap (exact award timing unverified).

## Additional Details


**Level history (OOC):** Joined at level 13 in Session 35; working level 14 in Batch 14 (exact award unverified); level 16 at the Session 57 split.

### Unique Abilities

### Inventory
