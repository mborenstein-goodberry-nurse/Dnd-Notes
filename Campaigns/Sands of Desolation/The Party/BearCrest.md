---
type: Creature
subtype: PC
date: 04-03-2026
campaign: Sands of Desolation
world: Astodan
summary: Wanton Bearcrest, described as awakened brown bear and bearfolk; Circle of the Moon druid and apparent barbarian,
  killed by Evil Noisy Owlbear.
status: Dead
aliases:
- Bear
- Wanton Bearcrest
- Bear Crest
tags: []
attitude: Friendly
alignment: Unknown
statusAsOf: '[[Telephone with Emily (Missed Session)]]'
player: Zach
race: Unknown
class:
- '[[Druid]]'
- '[[Barbarian]]'
subclass:
- '[[Circle of the Moon]]'
- null
level: 16
home: null
location: '[[Griffin Home]]'
affiliations: []
relations:
- person: '[[Worlds/Astodan/People/Evil Noisy Owlbear|Evil Noisy Owlbear]]'
  type: Target of investigation; killed by counterpart
  certainty: S58 pursuit; observed killing S71
image: null
party: Material Plane
startingLevel: 16
---
# BearCrest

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

Wanton Bearcrest was introduced as an awakened brown bear (S57) and described himself as bearfolk (S60). His original ancestry is therefore unconfirmed; appearance and shapeshifting do not resolve the conflict. Circle of the Moon Druid directly confirmed in S69; Barbarian strongly supported by Rage, exact subclass and level distribution unknown.

## Background & History

He expected to become an ordinary bear upon completion of his ancestral task. His ancestors are the source of his inquisitorial authority; he was tasked with tracking Owlbear and recovering a sacred relic, with Evil Noisy Owlbear specifically established as his target. No named religious order, identity of the ancestors or relic identity is established.

## Personality & Motivations

Ancestral duty, protection of nature and pursuit of Evil Noisy Owlbear shaped his adventuring purpose. His ancestors regarded the Necrotic Spires as an affront to nature and called for their destruction (S58). He urged Alaric to protect his people and assisted the rescue of Queen Isabel by tracking scents, carrying companions and recovering her family tree for Diane (S69–70).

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





- **[[The Gay Clicker]] (Session 57):** Assigned to the Material Plane party at the formal split; all characters advance to **level 16**.

- **[[All the Homies love Garth the Guild Guard]] (Session 58):** Travels with the Material Plane party to the Griffin Empire and stops in Bloomsburrow.

- **[[All the Homies love Garth the Guild Guard]] (Session 58):** Receives an axe formerly belonging to Owlbear via Thornwick; uses its scent to track Evil Noisy Owlbear toward the Dwarven Forge. Exact axe identity, which prior Owlbear incarnation held it, and its equivalence to the sacred relic are unknown.

- **[[What the hell happened at Tangambalanga]] (Session 60):** Repairs John Athen’s armor, investigates necromancy, locates Divari and attempts to pick the dungeon lock. Calls himself bearfolk in A20, conflicting with the existing awakened bear description; race/class remain unresolved.

- **[[Corrupted Castle Calamity]] (Session 69):** Urges [[Alaric]] to protect his people, confirms Circle of the Moon from his sheet and uses Rage before assuming owlbear form.

- **[[What Goes Up, Must Come Down]] (Session 70):** Assumes [[Ice Spider Queen]] form, tracks two additional human scents, helps locate the queen and finds her family tree and cage key. Gives the document to [[Diane]].

- **[[Telephone with Emily (Missed Session)]] (Session 71):** A mysterious spine is removed along with a fragment of bone. At an alchemist’s establishment he makes **three [[Constitution]] saving throws**; the alchemist dies for an unclear reason. A second spine paralyzes him and [[Evil Noisy Owlbear]] kills him. Remains and companions’ response unknown.

## Additional Details


### Unique Abilities

**Historical build (OOC):** Working level 16 at S57–71. Circle of the Moon Druid confirmed in S69; Barbarian strongly supported by Rage; exact levels/subclass unknown. Awakening as brown bear vs self-described bearfolk unresolved. Demonstrated Rage followed by owlbear shape (S69) and Ice Spider Queen form (S70); these are campaign evidence, not a normal universal Wild Shape rule or a new ancestry. S71 two spine incidents, Constitution saves and paralysis recorded; cause and full mechanics unknown.

### Inventory

- Received former Owlbear axe via Thornwick S58, used its scent for tracking; exact axe/relic identity and post-death custody unknown.
- Isabel's family tree recovered S70 and given to Diane. No verified remaining equipment or relic possession.

**Class evidence:** A33 00:19–00:24; Rage is strong evidence of Barbarian but exact levels and subclass are unconfirmed.

**Death boundary:** Confirmed Dead in Griffin Home (S71). The first spine, alchemist’s death and second spine/paralysis are not independently attributed to a specific cause simply because the counterpart was present at the final encounter. Remains and companion response unknown.

> [!note]- Legacy alignment (OOC)
> Prior recorded alignment: **Lawful Good**. Independent confirmation was not located in the in-scope evidence review; current alignment metadata is Unknown. The prior value is retained here for provenance, not established canon.
