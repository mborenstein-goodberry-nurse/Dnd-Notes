---
type: Creature
subtype: PC
date: 04-07-2026
campaign: Sands of Desolation
world: Astodan
summary: Thri-Keen bard transformed into an Ice Devil by Absolute Damnation and banished from the Material Plane; retired,
  not confirmed dead.
status: Retired
aliases:
- Jiminey Frickit
tags: []
attitude: Unhelpful
alignment: Unknown
statusAsOf: '[[What Goes Up, Must Come Down]]'
player: Daniel
race: Thri-Keen
class: '[[Bard]]'
subclass: '[[College of Lore]]'
level: 16
home: null
location: null
affiliations: []
relations:
- person: '[[Biara]]'
  type: Infernal contract counterparty; signed in Session 68
  certainty: Confirmed; full terms unresolved
- person: '[[Worlds/Astodan/People/Raven Queen|Raven Queen]]'
  type: Claims she took his brother at age eleven
  certainty: Jimminey’s S57 testimony; circumstances unknown
image: null
party: Material Plane
startingLevel: 16
---
# Jimminey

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



Four-armed telepathic musician stranded on Astodan.

His former Thri-Keen form is the recorded playable ancestry. After Absolute Damnation he becomes an Ice Devil (ice spear variant); the new form is not a new PC profile.

## Background & History

A telepathic, four-armed musician stranded on Astodan. In S57 he says the Raven Queen took his brother when he was eleven; in S58 he claims to be seven, says his brother shot down his ship while he was attempting to return him to their parents, and says he has been stranded for two years and does not sleep. Preserve both as his testimony; chronology, age and the brother’s fate remain unresolved.

## Personality & Motivations

Communicates and performs music telepathically. His recorded goal of returning his brother to their parents and later willingness to spare his fellow adventurers from the infernal contract suggest concern for others, alongside reckless choices. His killing of Weary occurred during ghost possession; he apologized after its end, uncertain of what he did. He tested the Red Queen’s apparent armor when she refused the party leave. Cooperation with Biara after Absolute Damnation occurred under the contract’s influence, not evidence of informed voluntary allegiance.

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

- **[[All the Homies love Garth the Guild Guard]] (Session 58):** Performs telepathically at [[Bloomsburrow|Critterer Crawlies]] and earns **30 gp**; hears reports about Tangambalanga.

- **[[What the hell happened at Tangambalanga]] (Session 60):** Finds an [[Inscribed Golden Necklace]] and **30 gp**; Hisirdoux’s ring grows heavier when he approaches.

- **[[Battle for Weary's Keep]] (Session 61):** Knocked unconscious at the start of combat with the Wraith King.

- **[[Collin Fucks Me In-Game]] (Session 62):** Possessed by a ghost, attacks allies and kills petrified Weary with Shatter. Possession ends; he apologizes after the resurrection. Uses Cutting Words, supporting College of Lore.

- **[[Hit the Ground Running]] (Session 68):** Uses [[Suggestion]] on Vandur Hillcrest (magically compelled cooperation, not voluntary personal allegiance); signs [[Biara]]’s contract of servitude without understanding its true text. Casts [[Heat Metal]], revealing her disguise. The recorded contract sells his soul and threatens penance if broken; precise wording, enforcement and release remain unresolved.

- **[[Corrupted Castle Calamity]] (Session 69):** Progressively petrifies under Absolute Damnation. If he dies during the process, his soul would become a merregon in the Blood War; surviving leads to a different infernal form.

- **[[What Goes Up, Must Come Down]] (Session 70):** Accepts the transformation, emerges from his exoskeleton as an Ice Devil and protects [[Biara]] under the contract’s influence. After her defeat he is banished from the Material Plane. His destination and possible reversal remain unknown. His PC career ends; [[Veldrin]] takes his discarded exoskeleton head and banjo.

## Additional Details


### Unique Abilities

**Historical build (OOC):** Level 16 Thri-Keen Lore Bard; Cutting Words supports subclass, telepathy and four arms recorded. Shatter and Heat Metal demonstrated; Suggestion use is not voluntary allegiance of its target. S62 ghost possession ended; no enduring possession power established.
- S68 contract of servitude and S69 Absolute Damnation: progressive petrification; reported potential merregon outcome if he died, otherwise different infernal form. S70 survives to an Ice Devil (ice spear variant), fire immunity demonstrated against Goose's potion. Retired after banishment; no full current statblock, class feature access, contract release or reversal assumed. Original playable class/race fields retained.

### Inventory

- Banjo and discarded exoskeleton head taken by Veldrin S70. Other possessions after banishment unverified.

- [[Inscribed Golden Necklace]] — retained through Session 62; properties unknown.

**Retirement:** Involuntary end to the character’s adventuring career, not a confirmed death. The location of his other belongings and the infernal contract’s continuing enforceability remain unknown. Player decision: Retired.

> [!warning]- Private appearance — [[The Unforgetting]]
> Emily identifies the ice devil who expresses dislike of Soren in Hell as Jimminey (canonical S86.5, The Unforgetting, restricted account). The form is consistent with his earlier transformation. Whether Soren recognizes him is unknown. Last privately observed location: Hell; Retired status and party-facing location/statusAsOf unchanged.

**Identity and contract:** Retired is the involuntary end of his PC career, not confirmed death. Thri-Keen/Lore Bard metadata describes his original playable form, not the transformed Ice Devil. Biara’s defeat does not establish release or reversal. S62 ghost possession does not prove voluntary killing or that Collin personally commanded the ghost. Last publicly known location remains unknown after banishment; the later private Hell encounter does not establish common knowledge or freedom from the contract.

> [!note]- Legacy alignment (OOC)
> Prior recorded alignment: **Chaotic Neutral**. Independent confirmation was not located in the in-scope evidence review; current alignment metadata is Unknown. The prior value is retained here for provenance, not established canon.
