---
type: Creature
subtype: NPC
date: 12-06-2026
world: Astodan
campaigns:
- Sands of Desolation
status: Alive
statusAsOf: '[[Campaigns/Sands of Desolation/Session Journal/Lore Galore|Lore Galore]]'
attitude: Friendly
location: '[[Worlds/Astodan/Places/Gilbert''s Guild Gate|Gilbert''s Guild Gate]]'
home: null
origin: null
affiliations: []
relations:
- person: '[[Campaigns/Sands of Desolation/The Party/Ozzy|Ozzy]]'
  type: Former employee
  certainty: Confirmed
aliases:
- Zarth
summary: Legless goblin merchant encountered in several settlements; former employer of Ozzy and seller of a counterfeit
  Deck of Many Things to Grayson.
portrait: null
tags: []
---

# Zorth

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

At Gilbert’s Guild Gate he sells the party supplies and passes five dark-metal coins to Weary despite the party’s objections. He claims a visitor traded ancient knowledge and the coins to him with instructions to distribute them, including one for Ozzy. His knowledge of their curse and motive for passing them on are not established.

Zorth is an elderly-looking, legless goblin merchant who moves using his arms and a wheeled stool. The party first encounters him in [[Worlds/Astodan/Places/Foo Fighters|Foo Fighters]] territory and later meets him in other settlements. He claims an expedition into the [[Worlds/Astodan/Places/Infinite Mausoleum|Infinite Mausoleum]] cost him his legs. He sells [[Campaigns/Sands of Desolation/The Party/Grayson|Grayson]] a deck later revealed to be a nonmagical counterfeit, but whether he knowingly deceived Grayson is unclear.

At a shop in [[Worlds/Astodan/Places/Goldsmare|Goldsmare]], Zorth recognizes [[Campaigns/Sands of Desolation/The Party/Ozzy|Ozzy]] as a former employee from three years earlier. Their encounter involves a memory orb and revelations of Ozzy’s past activities, including pickpocketing merchants, schemes involving a large bank and theft from the Griffin Empire. Another goblin employed by Zorth is killed in the encounter and the orb is destroyed. The precise mechanics of the incident, the nature of Zorth’s business beyond the shop, and his subsequent attitude toward the party are unclear.

In [[Worlds/Astodan/Places/Renline|Renline]], he offers [[Campaigns/Sands of Desolation/The Party/Jonks|Jonks]] a Fire Elemental Gem in exchange for information about Ozzy’s whereabouts. Whether the bargain was completed is unknown.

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

- **[[Campaigns/Sands of Desolation/Session Journal/Travel & Lore for Weary|Travel & Lore for Weary]] (Session 19):** Grayson visited Zorth's shop and asked about magical wares. Zorth displayed a purported [[The Wanderer's Guide to the Multiverse/Treasure/Deck of Many Things|Deck of Many Things]] and a magical hand axe. He sold the **two objects together for 75 gp** and claimed the axe came from a northern mausoleum. He could not identify or duplicate a small metal ball Grayson showed him. The authenticity of the deck and the axe's properties were not established during the purchase.
- **[[Campaigns/Sands of Desolation/Session Journal/Into the Fiery Butthole|Into the Fiery Butthole]] (Session 20 — discovery elsewhere; Zorth not present):** Grayson drew from the purchased deck and found it to be a **nonmagical counterfeit** with crude illustrations; no real Deck of Many Things effect occurred. This is a later discovery about **Zorth's prior sale**, not a second encounter with him. The hand axe remains unidentified.

- **[[Campaigns/Sands of Desolation/Session Journal/To the Infinidungeon!|To the Infinidungeon!]] (Session 28 — second encounter):** The party meets the same legless goblin merchant again in a goblinoid settlement tentatively called **Machaimia**. He offers rare magical wares and presents another purported [[The Wanderer's Guide to the Multiverse/Treasure/Deck of Many Things|Deck of Many Things]]; **this particular deck is not acquired or proven to be the same counterfeit** sold to Grayson in Session 19. He discusses an enchanter's caravan near [[Worlds/Astodan/Places/Infinite Mausoleum|Infinite Mausoleum]] and claims an earlier expedition into the mausoleum cost him his legs. A Ring of Spelling, glass cube, and dubious goggles feature in the purchases; their exact ownership and some item identities are unconfirmed.

- **[[Campaigns/Sands of Desolation/Session Journal/Death of a Wanderer|Death of a Wanderer]] (Session 36 — possible encounter):** Ozzy visits a shop with a legless goblin, likely Zorth; the original notes do not name the merchant or establish what happens there.
- **[[Campaigns/Sands of Desolation/Session Journal/We Forget Consent|We Forget Consent]] (Session 43):** Legless goblin shopkeeper and [[Campaigns/Sands of Desolation/The Party/Ozzy|Ozzy]]’s former employer. He recognizes her after three years; a memory orb reveals prior thefts, another goblin employee dies, and the orb is destroyed. The mechanics remain unclear.
- **[[Campaigns/Sands of Desolation/Session Journal/The Whole Burrito|The Whole Burrito]] (Session 49):** In Renline, Zorth offers [[Campaigns/Sands of Desolation/The Party/Jonks|Jonks]] a fire [[The Wanderer's Guide to the Multiverse/Treasure/Elemental Gem|Elemental Gem]] in exchange for Ozzy’s whereabouts. Jonks likely does not disclose them; no transfer of the gem is established.


- **[[Campaigns/Sands of Desolation/Session Journal/Lore Galore|Lore Galore]] (Session 52):** Wynn and Weary inspect the coins at Zorth’s shop (A11 00:00–00:19). Wynn experiences discomfort; Weary receives them and later struggles to relinquish them. Narci identifies their connection to the Fox. Friendly attitude retained from the approved prior checkpoint pending review; the coin incident raises concern but is not proof of deliberate malice.

## Additional Details

**Business and merchandise:** His shop names, home settlement and wider trading connections are unknown. The counterfeit sold to Grayson is tracked separately as [[Campaigns/Sands of Desolation/Other/Counterfeit Deck of Many Things|Counterfeit Deck of Many Things]]. The second displayed deck was not acquired and its authenticity remains unknown.

**Unresolved:** Whether the earlier sale was deliberate deception, the provenance and properties of Grayson's hand axe, and Zorth's reasons for seeking Ozzy in Renline.

> [!warning]- ✧ Out-of-Character Knowledge
> *Player-only information.* In December 2026, Wiley confirmed both Zarth and Zorth are accepted spellings. Mason selected Zorth and explicitly confirmed the earlier merchant recorded as Zoff and the later merchant are the same NPC. Zoff is a superseded transcription, not an established in-world alias. The original sources retain their historical spelling. This consolidation does not imply the party knew all of his history at earlier encounters.
