---
type: Creature
subtype: PC
date: 04-17-2026
campaign: Sands of Desolation
world: Astodan
summary: Firefly-like Paladin, former guide to the Shadowfell party; player has departed.
status: Player Departed
aliases: []
tags: []
attitude: Friendly
alignment: null
statusAsOf: '[[Here comes Trouble, and make it Double]]'
player: River
race: null
class: '[[Paladin]]'
subclass: null
level: null
home: null
location: '[[Shadowfell (Astodan)]]'
affiliations: []
relations:
- person: '[[Worlds/Astodan/People/Helm (Deity)|Helm (Deity)]]'
  type: Deity worshipped
  certainty: S72
- person: '[[Worlds/Astodan/People/Narci|Narci]]'
  type: Guide assigned to Shadowfell expedition
  certainty: S63 observed; no permanent service or organization membership
- person: '[[Worlds/Astodan/People/The Fox|The Fox]]'
  type: Adversary who inflicted soul-linked wing impairment
  certainty: S72 witnessed
- person: '[[Worlds/Astodan/People/Envoy of Myrkul|Envoy of Myrkul]]'
  type: Provided partial supernatural treatment
  certainty: S72 accidental invocation, twenty years payment; no ongoing patronage
image: null
party: null
---
# Caspian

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

A silvery-black armored firefly-like adventurer carrying a lamp, speaking Common. Mechanical race and subclass are unknown. Paladin is established by A25 and corroborated by A28.

## Background & History

Narci sent Caspian ahead to guide the Shadowfell expedition. He meets the adventurers after their forest fire and leads them toward Castle Ravenbrook. His earlier life, origin and family remain unknown.

## Personality & Motivations

Seeks to bring light to the darkness of the Shadowfell. He is initially wary of the adventurers after witnessing their forest fire, but agrees to guide them and favors visiting Castle Ravenbrook. His broader goals and personality remain incompletely documented.

He distrusts [[Frail Grim]]’s advice because of her allegiance to the [[Raven Queen]] and favors seeking Shadar-Kai assistance before entering the city.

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

- **[[We Go Under Mourn]] (Session 63):** Meets the expedition in a cave; Narci’s intended guide. Wins arm-wrestling contest with Wynn, determining route to Ravenbrook.

- **[[The Shadows Loom]] (Session 64):** Continues to guide the party in-world while River is absent.

- **[[Castlevania]] (Session 65):** A28 recap confirms he guided the expedition to Castle Ravenbrook; presence inside and player attendance unconfirmed.

- **[[Waffles cries after a rock]] (Session 66):** Guides the group north and investigates the occupied flail snail shell. The group survives the encounter, but combat details are missing. His guidance is credited in Session 67; River was probably absent, so no specific later action is assigned.

- **[[Here comes Trouble, and make it Double]] (Session 72):** The Fox severs his ability to use his wings. Caspian identifies [[Worlds/Astodan/People/Helm (Deity)|Helm]] as his deity; an accidental invocation summons an [[Worlds/Astodan/People/Envoy of Myrkul|envoy of Myrkul]], not the god himself. The envoy partially restores one wing, takes **20 years of his lifespan**, and leaves a whitish hand-shaped mark. He remains unable to fly. The envoy describes the injury as an eternal curse and claims it cannot lift it while the responsible being remains in the land.

### Guide and injuries
Introduced S63 after forest fire; identifies goal of bringing light to the darkness. Narci's illusory firefly is separate, not Caspian's familiar. Familiar with regional travel, chooses Ravenbrook after arm-wrestling Wynn; S66 wary of Frail's Queen allegiance, advises seeking Shadar-Kai aid. Examines occupied flail snail shell, encounter details incomplete. Route credited S67, no individual attendance inferred.
- S72 hallucinatory parasite encounter and friendly fire, then Fox severs both wings’ spiritual connection though intact. Aid from Aldren via Mold Earth helps climb. Caspian accidentally invokes envoy of Myrkul by drawing wrong symbol while seeking Helm's help; deity remains Helm, no conversion, refusal or direct Myrkul manifestation. Actual height changes from 5 feet 11 inches to 6 feet, companions perceive earlier height; whitish hand-shaped mark remains, **20 years lifespan** taken. Partial wing movement restored, still unable to fly. Envoy's claim of eternal curse until responsible being leaves land is attributed, not universal rule. Absent at S75, no tested recovery after either spire.

## Additional Details


### Unique Abilities

**Historical build (OOC):** Paladin; firefly-like appearance but race, subclass and individual level unknown (Shadowfell party level is not his verified level). S72: Fox severed connection to his wings; they remained present. An envoy of Myrkul partly restored movement to one wing, taking **20 years of lifespan** and leaving a whitish hand-shaped mark. Still unable to fly; reported eternal-curse condition attributed to the envoy, not universal mechanics. Actual height increased from 5 ft 11 in to 6 ft in that event. Helm remains his deity; no new class/divine affiliation inferred.

### Inventory

No specific magic item or confirmed current inventory; wing injury is a condition, not item damage.

> [!note]- Historical character metadata (OOC)
> Earlier alignment field: **Lawful Good**. Unverified legacy classification, not a current confirmed alignment.

**Party history and status (OOC):** formerly a Shadowfell expedition member and guide. River’s departure confirmed by Mason in Pass 8 final approval; **Player Departed** and no current party assignment. S72 remains last direct appearance, Shadowfell last confirmed broad location. No fictional departure, death, subsequent flight recovery or level advancement inferred. Separate individual from Goose Wilder, also Player Departed. Paladin confirmed; race, subclass and exact level unknown.
