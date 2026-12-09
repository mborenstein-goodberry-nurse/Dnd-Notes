---
type: Creature
subtype: PC
date: 03-29-2026
campaign: Sands of Desolation
world: Astodan
summary: Kobold necromancy wizard who joined the adventuring company in Session 16 while fleeing a wealthy necromancer.
status: Active
aliases:
- Jonks
tags: []
attitude: Friendly
alignment: Neutral Good
statusAsOf: '[[The Gay Clicker]]'
player: Daniel
race: '[[The Wanderer''s Guide to the Multiverse/Races/Kobold|Kobold]]'
class: '[[Wizard]]'
subclass: '[[School of Necromancy]]'
level: 16
startingLevel: 12
home: null
location: '[[Gaia''s Cradle]]'
affiliations: []
relations:
- person: '[[Ursula]]'
  type: Wife; killed in Cinderfang's lair
  certainty: Confirmed (Jonks testimony)
- person: '[[Cinderfang]]'
  type: Former enslaving master; killed Ursula
  certainty: Confirmed (Session 22)
- person: '[[Jonks Jr|Jonks Jr.]]'
  type: Creator/former master and continuing loyal companion
  certainty: DM confirmed (Session 24)
image: '[[z_Assets/Sands of Desolation/Jonks.jpg]]'
party: Shadowfell
---
# Jonks

> [!fas-infobox] ✧ Party Member Overview
> ![[z_Assets/Sands of Desolation/Jonks.jpg|240]]
>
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

## Description

**Level history (OOC):** Starting level 12 (Session 16); current/final level 13 at the Session 37 reconstruction checkpoint, based on shared party progression. Joined after level 12 was established and before the confirmed level 13 reminder. Working level 14 at Batch 14 (exact award session unverified).

Jonks is a **kobold wizard who practices necromancy**. He introduced himself to the company in a New Phyrexia potion shop and joined the expedition while avoiding an unnamed wealthy necromancer. The historical record does not reliably establish his physical features beyond being a kobold, his age, or where he was born.

## Background & History

In a more detailed **in-character introduction recorded in Session 20**, Jonks recounted that he had been enslaved by a dragon, that the dragon killed his wife by stepping on her, and that he subsequently served a necromancer before fleeing with some of that master's possessions to pursue necromancy for himself. These are **Jonks's own claims**, not independently verified biographical facts; the first introduction recorded in [[A Deal Broken|Session 16]] establishes that a wealthy necromancer was pursuing him. Whether his former master and that pursuer are definitely the same individual should remain open until confirmed. In [[Session of Nat 20s|Session 17]], Jonks suspected that an attacker might be his former master; the identification was not verified.

## Personality & Motivations

Jonks is **openly enthusiastic about necromancy**, speaking matter-of-factly about reanimating the dead and intending to turn a recovered corpse into an undead servant (success unconfirmed). His account of taking his former master's possessions suggests a desire for **independence in his magical practice**, while the pursuit gives him an immediate reason to keep moving. He also acts alongside the company: he provided magical refuge with *[[Rope Trick]]* and helped extract Hero's Bane despite injury to his hand. His larger personal ambitions, his relationship with his wife, and the identity of his pursuer remain to be confirmed.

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


- **[[A Deal Broken]]:** Joined the traveling party after the New Phyrexia potion-shop encounter; accompanied the company during the unnatural storm and flight toward Foo Fighter territory.
- **[[Session of Nat 20s]]:** Joined the investigation of the devastated Outskirts settlement. Acquired a body he intended to reanimate as an undead servant; the original journal does not record the completed animation, but the player later confirmed this was when [[Jonks Jr|Jonks Jr.]] was created. Received a coin from [[The Fox]], with no established effect.

- **[[Into the Fiery Butthole]] (Session 20):** Used *[[Rope Trick]]* as a refuge during the sword-driven intraparty conflict.
- **[[A Mound of Flesh]] (Session 21):** Extracted [[Havoc's Sword]] using a magical hand and suffered visible hand corruption. The person called "Haley" (probably [[Amorpha]]) stabbed him to interrupt the hold. Lasting harm or full reversal is unverified.

- **[[Away to the Caldera!]]:** Recognized [[Cinderfang]]'s former lair and remembered his wife [[Ursula]]'s death. Drew on his necromancer master's knowledge to help bypass the gate, nearly fell onto the exposed hemisphere, and attacked Cinderfang after finding him imprisoned. The dragon survived and was later freed.
- **[[A Soul of Light]]:** Investigated [[Luz]], identified her as a visibly manifested whole soul, and gave her a temporary name. Cast *[[Summon Greater Demon]]* and was reunited with [[Jonks Jr|Jonks Jr.]], whom Wiley identified as the same former companion. JJ remained loyal and apparently drew fiends away. Jonks gained a level of exhaustion; future summoning mechanics are unconfirmed.

- **[[A Fucking Hydra of all Things...]] (Session 30):** Deceived by Evil Noisy Owlbear, attacked the original, and was swallowed by Mirage. Drew Vizier, Void, Knight, Rogue and Key from the genuine deck; actual effects pending Wiley’s notebook.
- **[[We Be Fishing]] (Session 31):** Participated in the voyage and fought the Mummy Lord. Jonks Jr. attempted to rescue him from the water.

- **[[Highlander Rules]] (Session 40):** Returns to the company at the royal ball; later attendance not established.

- **[[Perserverance]] (Session 46):** Player confirms Jonks attended the battle in Helm; individual combat actions are not recovered.

- **[[Zach Dies Again]] (Session 47):** Summons a demon; guards mistakenly blame [[Kona Threeman]] and kill him. Reanimates Kona’s corpse as a zombie. Acquires an [[Efreeti Bottle]]; Wiley tentatively recalls it coming from the deck, but the exact card and acquisition timing remain unconfirmed.

- **[[When you mess with the Bean]] (Session 48):** Summons an efreeti from the bottle to aid the party against the Avatars of Death; wishes and remaining uses unknown.

- **[[The Whole Burrito]] (Session 49):** Investigates [[Windell]] and a silver Dragonborn gathering intelligence on the Templars of Fate. Steals a magical ruby and 20 gp; retains a [[Necrotic Focusing Stone|necrotic focusing stone]] (probably the ruby). [[Zorth]] offers a Fire Elemental Gem for [[Ozzy]]’s whereabouts; disclosure unlikely and transfer unconfirmed. JJ and JK remain in the cart at Yomen’s Rest.

- **[[Code Names for Gay Sex]] (Session 50):** Releases the Efreeti from [[Jonks's Efreeti Bottle]], attempts to weaponize the engine using JJ and KJ, and casts Fireball in the coach. KJ is consumed and the reanimated Dragonborn is killed by defenders. Jonks is wanted by Renline authorities and evades detection by removing his mask; disguises JJ to help transport the cart. The bottle is expended after Thornwick’s wishes. Player recalls likely absence in Sessions 51–52; no individual subsequent location verified.

- **[[Let us Battle!]] (Session 53):** Uses Wall of Fire to funnel advancing enemies. Probably absent in Session 54; Session 55 attendance unverified.

- **[[Thornwick Fingered Gideon... TO DEATH!!!]] (Session 56):** Likely present at the final battle; the DM specifically recalls Daniel attending. Individual actions unknown.

- **[[The Gay Clicker]] (Session 57):** Assigned to the Shadowfell party at the formal split; all characters advance to **level 16**.

## Additional Details


### Unique Abilities

### Inventory

> [!note]- Additional character art
> **Character sketch**
> ![[z_Assets/Sands of Desolation/Jonks Sketch.jpg|360]]
