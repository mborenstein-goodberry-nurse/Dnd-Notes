---
type: Creature
subtype: NPC
date: 12-06-2026
world: Astodan
campaigns:
- Sands of Desolation
status: Alive
statusAsOf: '[[Diamonds are a Girl''s Best Friend]]'
attitude: Mixed
location: '[[Zorth''s Emporium]]'
home: null
origin: null
affiliations: []
relations:
- person: '[[Ozzy]]'
  type: Former employee
  certainty: Confirmed
aliases:
- Zarth
summary: Long-lived, legless goblin merchant whose stationary cave shop has shifting entrances; serves an unidentified master.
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

Zorth is an elderly-looking, legless goblin merchant who moves using his arms and a wheeled stool. His [[Zorth's Emporium|emporium]] is a stationary cave reached through relocated shop entrances. He claims the [[Infinite Mausoleum]] cost him his legs, and attributes their inability to remain restored to his master. He displays unusual longevity and knowledge, trades in rare magical goods, commands numbered goblin staff, and keeps a beholder. [[Ozzy]] is a former employee. Zorth has distributed cursed coins on another visitor's instructions, but his knowledge of their curse is uncertain. He recognizes [[Phoebe]]'s amulet and fears provoking conflict between her patron and his own; his master is not physically present and awaits stellar alignment. The master's identity, Zorth's nature and the contents of the restricted mural or calendar remain mysteries.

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


- **[[Travel & Lore for Weary]] (Session 19):** Grayson visited Zorth's shop and asked about magical wares. Zorth displayed a purported [[The Wanderer's Guide to the Multiverse/Treasure/Deck of Many Things|Deck of Many Things]] and a magical hand axe. He sold the **two objects together for 75 gp** and claimed the axe came from a northern mausoleum. He could not identify or duplicate a small metal ball Grayson showed him. The authenticity of the deck and the axe's properties were not established during the purchase.
- **[[Into the Fiery Butthole]] (Session 20 — discovery elsewhere; Zorth not present):** Grayson drew from the purchased deck and found it to be a **nonmagical counterfeit** with crude illustrations; no real Deck of Many Things effect occurred. This is a later discovery about **Zorth's prior sale**, not a second encounter with him. The hand axe remains unidentified.

- **[[To the Infinidungeon!]] (Session 28 — second encounter):** The party meets the same legless goblin merchant again in a goblinoid settlement with signs read as **Machaimia**; its official name is unverified. He offers rare magical wares and presents another purported [[The Wanderer's Guide to the Multiverse/Treasure/Deck of Many Things|Deck of Many Things]]; **this particular deck is not acquired or proven to be the same counterfeit** sold to Grayson in Session 19. He discusses an enchanter's caravan near [[Infinite Mausoleum]] and claims an earlier expedition into the mausoleum cost him his legs. A Ring of Spelling, glass cube, and dubious goggles feature in the purchases; their exact ownership and some item identities are unconfirmed.

- **[[Death of a Wanderer]] (Session 36 — possible encounter):** Ozzy visits a shop with a legless goblin, likely Zorth; the original notes do not name the merchant or establish what happens there.
- **[[We Forget Consent]] (Session 43):** Legless goblin shopkeeper and [[Ozzy]]’s former employer. He recognizes her after three years; a memory orb reveals prior thefts, the original notes report Ozzy killing a goblin employee identified as Three with the orb, and the orb is destroyed. The mechanics remain unclear.
- **[[The Whole Burrito]] (Session 49):** In Renline, Zorth offers [[Jonks]] a fire [[Elemental Gem]] in exchange for Ozzy’s whereabouts. Jonks likely does not disclose them; no transfer of the gem is established.


- **[[Lore Galore]] (Session 52):** Wynn and Weary inspect the coins at Zorth’s shop (A11 00:00–00:19). Wynn experiences discomfort; Weary receives them and later struggles to relinquish them. Narci identifies their connection to the Fox. Mixed attitude reflects the counterfeit sale, cursed coin distribution, and helpful trade and information; his knowledge of the curse or intention to deceive is not established.

- **[[Diamonds are a Girl's Best Friend]] (Session 59):** Recognizes the group’s association with Ozzy and says he misses her. Explains his stationary cave shop and shifting entrances. Regenerate restores his legs momentarily before they detach; he attributes this to his master. Recognizes Phoebe’s amulet and fears a tattoo could provoke conflict. Says his master is not physically present, awaits stellar alignment, and mentions a restricted mural/calendar. An Insight check of 29 reveals unusually long life and knowledge. Offers Phoebe a free ring if she does not return; speaks an unfamiliar language as the party leaves.

## Additional Details

Narci later identifies the Fox as a maker of cursed coins; Zorth distributed five such coins in S52. This does not establish that he knew their effects, serves the Fox, or that the Fox is his unnamed master. Existing Mixed attitude and assistant-numbering uncertainty remain unchanged.


**Business and merchandise:** His stationary cave shop is accessed via shifting entrances; actual cave location and wider trading connections remain unknown. The counterfeit sold to Grayson is tracked separately as [[Counterfeit Deck of Many Things]]. The second displayed deck was not acquired and its authenticity remains unknown.

**Unresolved:** Whether the earlier sale was deliberate deception, the provenance and properties of Grayson's hand axe, and Zorth's reasons for seeking Ozzy in Renline.

> [!warning]- ✧ Out-of-Character Knowledge
> *Player-only information.* In December 2026, Wiley confirmed both Zarth and Zorth are accepted spellings. Mason selected Zorth and explicitly confirmed the earlier merchant recorded as Zoff and the later merchant are the same NPC. Zoff is a superseded transcription, not an established in-world alias. The original sources retain their historical spelling. This consolidation does not imply the party knew all of his history at earlier encounters.

**Numbered assistants:** One is his top goblin; Two was killed by Zorth; Three is his strong bouncer; Four is mysterious; Five has magical tattoos; Six is unusually intelligent; Seven, Eight and Nine are connected in an unspecified way. Session 43’s original account identifies the slain goblin as Three; in Session 59 Zorth describes Two as the one he killed and Three as his bouncer. The numbering discrepancy and whether the deaths refer to the same event are unresolved; no duplicate or separate assistant profiles are created.

**Open questions:** [[Who Is Zorth's Master]], [[Zorth's True Nature]] and [[The Stellar Alignment]].

> [!warning]- Stage 2 — restricted supplemental evidence
> Globby Glore was the crossed-out signage; Machaimia is the replacement lettering and is tentatively recalled by Wiley as an Owlbear-founded religion. Meshites is what the residents called themselves. No confirmed official settlement name or equivalence of these terms.
