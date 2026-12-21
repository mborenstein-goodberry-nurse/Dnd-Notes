---
type: Creature
subtype: PC
date: 10-23-2026
campaign: What Lies Beneath
world: What Lies Beneath
player: Wiley
race: "[[Lizardfolk]]"
class: "[[Druid]]"
subclass: "[[Circle of Stars]]"
level: 7
status: Active
statusAsOf: "[[Through the Eyes of Creation]]"
home: Unknown
location: "Forest beneath [[Xurxus's Capital]]"
affiliations: []
relations: []
aliases: []
summary:
image:
tags: []
---
# Athlas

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

Athlas is a gray-scaled [[Lizardfolk]] [[Druid]] with a long tail, clawed hands, and a druidic appearance. He first approached the group concealed beneath heavy robes and a hood, quietly carving a piece of bone into a sharpened implement. His appearance and manner initially concealed his identity from the others.

## Background & History

Athlas told the group that his order had tasked him with locating the mysterious artifact. He has traveled through the orc-inhabited region before and was familiar with some of its dangers. The name, purpose, and location of his order, and his personal reasons for accepting the mission, have not yet been established.

## Personality & Motivations

Athlas initially appeared reserved and observant, allowing the others to notice his unusual appearance gradually. His stated objective is to find the artifact on behalf of his order. His wider beliefs and temperament remain to be learned through play.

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

### Session 1 — [[Leaky Tights to Freaky Fights]]
Athlas was first seen at the Leaky Tights, hooded and working a piece of bone into a blade. He followed the others to [[Darian Pageweather]]'s library, where he revealed that he was a lizardfolk acting on instructions from his order to find the artifact. He joined the expedition toward the goblin cave, having previously traveled in the surrounding region. At the cave he used [[Mold Earth]] to traverse an obstacle.

Wiley stepped away from the session because he was unwell, so Athlas did not participate in the later events. **This is an out-of-character explanation, not evidence of an in-world disappearance.** His precise in-world whereabouts at the session's end have not been established.

### Session 2 — [[The Things That Haunt Us]]
Athlas investigated the seemingly starless Wasteland sky and found that gaps in the cloud cover did not reveal a normal sky. In his vision he was a child, called **Ash** by his mother, receiving an apparently magical amulet meant to protect him and allow him to contact her. She used powerful locking magic and sent him through a secret passage while she and his father stayed behind to face an attack. Athlas heard screams, fled, and emerged to see a city burning. **The event's accuracy, the amulet's independent existence, and his parents' fates are not established.**

### Session 3 — [[Through the Eyes of Creation]]
Athlas fought the [[The Mind Gourger|Mind Gourger]] using [[Erupting Earth]] and the archer aspect of [[Circle of Stars|Starry Form]]. His stellar navigation equipment remained ineffective in the Wasteland. He openly described [[Xurxus]] as false on two occasions; these accusations are his character's perspective, not a confirmed divine fact.

During the discussion in [[Xethra]]'s sanctum, she looked into Athlas's mind and reacted angrily to what one divine sibling had apparently done to another, but did not disclose exactly what she saw. Athlas accepted Xethra's offer to share his sight. His individual custom subclass is pending, not yet defined.

## Additional Details

> [!warning]- OOC DM hint after Session 3
> Emily clarified that Xethra looking into Athlas's mind was an intentional hint of hidden history. The particulars remain unrevealed.


- **Still unknown:** The identity of Athlas's order, his home, and the full extent of his connection to the artifact.
- **Continuity:** Do not assume Athlas witnessed the aberration or the subsequent displacement into [[the wasteland]].

**Continuity:** His earlier absence from part of Session 1 was an OOC player absence, not a narrative event; Session 2 confirms participation without explaining how he rejoined the group.

**Follow-up:** Does he possess the childhood amulet outside the vision? What settlement did he see burning?
