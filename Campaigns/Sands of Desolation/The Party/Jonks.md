---
type: Creature
subtype: PC
date: 03-29-2026
campaign: Sands of Desolation
world: Astodan
summary: Kobold necromancy wizard and former slave; raven-like transformation and devotion to the Raven Queen; seeks his former
  master.
status: Active
aliases:
- Jonks
tags: []
attitude: Friendly
alignment: null
statusAsOf: '[[Quicky Licky Thornwicky]]'
player: Daniel
race: '[[The Wanderer''s Guide to the Multiverse/Races/Kobold|Kobold]]'
class: '[[Wizard]]'
subclass: '[[School of Necromancy]]'
level: 17
startingLevel: 12
home: null
location: '[[Shadowfell (Astodan)]]'
affiliations: []
relations:
- person: '[[Ursula]]'
  type: Wife; killed in Cinderfang's lair
  certainty: Confirmed (Jonks testimony)
- person: '[[Cinderfang]]'
  type: Former enslaving master; killed Ursula
  certainty: Confirmed (Session 22)
- person: '[[Worlds/Astodan/People/Jonks Jr|Jonks Jr]]'
  type: Former undead servant and loyal companion (deceased)
  certainty: S17 creation player-confirmed, S24 identity DM-confirmed, S74 death
- person: '[[Sherlock Bones]]'
  type: Animated skeleton retained and named at Ember’s Rest; ongoing role unknown
  certainty: Confirmed (Session 67)
- person: '[[Raven Queen]]'
  type: Devoted follower
  certainty: Session 78 recap
- person: '[[Frell]]'
  type: Marked and transformed by
  certainty: Session 77 contemporary account
- person: '[[Worlds/Astodan/People/Frail Grim|Frail Grim]]'
  type: Individual whose bird-like mark he willingly accepted
  certainty: S65 observed; effects unconfirmed
- person: '[[Worlds/Astodan/People/The Fox|The Fox]]'
  type: Adversary; unexplained coin and bodily manipulation
  certainty: S17, S75–77; exact influence unresolved
image: '[[z_Assets/Sands of Desolation/Jonks.jpg]]'
party: Shadowfell
---
# Jonks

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
>
> **Aliases:** `INPUT[inlineList:aliases]`

## Description


**Current appearance (Session 77 onward):** Raven-like wing, claw-like limb and second raven head; previous Fox-like features removed. The mark and inscription denouncing the Fox are recorded in the session. Mechanical race and abilities remain unverified; retain existing kobold metadata.

Jonks is a [[The Wanderer's Guide to the Multiverse/Races/Kobold|Kobold]] [[Wizard]] of the [[School of Necromancy]]. He joined the company while avoiding an unnamed wealthy necromancer. His loyal companion [[Jonks Jr|Jonks Jr.]] returned in a demonic form after an earlier loss and died in S74. Jonks bears a permanent bird-like mark from [[Frail Grim]] associated with the Raven Queen; he felt blessed after receiving it, but its actual effects are unknown. His age, birthplace and precise appearance beyond being a kobold remain poorly documented.

## Background & History

Jonks describes two periods of enslavement. The dragon [[Cinderfang]] caused the death of his wife [[Ursula]] (intent disputed); he subsequently served a necromancer, learning by observing and listening before escaping with some of the master's possessions. Cinderfang has since died. Jonks believes his second master remains alive but does not know his whereabouts. Whether that former master and the wealthy necromancer pursuing him are the same individual remains unconfirmed.

Before falling into [[Cinderfang]]’s service, Jonks and [[Ursula]] fled [[Dwarven Forge]]. He recalls atrocities committed in the dragon’s name; the precise acts remain unspecified.

## Personality & Motivations

Jonks is openly enthusiastic about necromancy and seeks independence in his magical practice. He maintained a close bond with JJ and called upon him for aid and comfort before JJ’s death in Session 74. After Cinderfang's death he expresses uncertainty about what comes next, but still wants to find and kill his former necromancer master. He willingly accepts Frail Grim's mark in support of restoring the Raven Queen, though its consequences are unknown.

The black fires at Ember’s Rest trigger traumatic memories of Cinderfang and his wife. He responds to a survivor’s cry and rescues [[Chalar-Nali]] with animated skeletons.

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

- **[[Away to the Caldera!]]:** Recognized [[Cinderfang]]'s former lair and remembered his wife [[Ursula]]'s death. Drew on his necromancer master's knowledge to help bypass the gate, nearly fell onto the exposed hemisphere, and attacked Cinderfang after finding him imprisoned. The party freed the dragon by cutting restraints; an agreement leveraged their past relationship, terms unknown. No proof curse cleansed or loyalty established.
- **[[A Soul of Light]]:** Investigated [[Worlds/Astodan/People/Luz|Luz]], identified her as a visibly manifested whole soul, and gave her a temporary name. Cast *[[Summon Greater Demon]]* and was reunited with [[Jonks Jr|Jonks Jr.]], whom Wiley identified as the same former companion. JJ remained loyal and apparently drew fiends away. Jonks gained a level of exhaustion; future summoning mechanics are unconfirmed.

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

- **[[The Shadows Loom]] (Session 64):** Recalls second enslavement under a necromancer, from whom he learned necromancy. Believes the former master lives and wants to kill him; whereabouts unknown. Identity with his pursuer unconfirmed.

- **[[Castlevania]] (Session 65):** Partial amnesia cured with Greater Restoration. Willingly receives a permanent bird-like mark from Frail; exact effect unknown. A Religion check leaves him feeling blessed.

- **[[Rest in Embers]] (Session 67):** Relives traumatic memories, rescues Chalar-Nali, retains and names [[Sherlock Bones]], and raises three further skeletons before departure. His Raven Queen mark is recognized by Char.

- **[[Two Against the Night]] (Session 74):** Battles a Nightwalker with Soren. [[Jonks Jr|JJ]] dies (cause not securely established); Jonks acquires a mysterious sphere nicknamed [[Campaigns/Sands of Desolation/Other/Necroegg|Necroegg]]. Its properties and formal name are unknown.
- **[[Back from the Break!]] (Session 75):** The Fox consumes a hand and returns it attached to the other arm; both hands remain on one arm. Ozzy retrieves the sphere for safekeeping; subsequent custody unverified. The Fox offers an opportunity to see JJ again, without an established agreement.
- **[[Skull and Bones|Skull and Bones]] (July 9, 2026):** Both hands remain attached to one arm; the group discusses his increasingly fox-like appearance. No new mechanical effect is established.

- **[[Quicky Licky Thornwicky]] (Session 78):** Shadowfell party advancement to **Level 17** is confirmed in the opening recap (exact award timing unverified).

- **[[A Change of Feathers|A Change of Feathers]] (Session 77):** Frell marks Jonks; the Fox-like features disappear, his hands are redistributed, a raven wing replaces the nub, and he develops a second raven-like head. The next recap describes full devotion to the [[Raven Queen]]. Mason tentatively recalls the Fox’s corruption ended when this influence began; residual connections and mechanical effects are unknown.
- **[[Quicky Licky Thornwicky]] (Session 78):** Travels with the group; player absent. Evacuation is discussed during the spire assault.

### Earlier history and companions
S16 introduces himself while fleeing a wealthy dangerous necromancer; escaped enslavement after observing and learning necromancy, stealing possessions including a spellbook. It is uncertain whether former master and pursuer are the same. S17 suspects the massacre figure is his former master, unconfirmed. No profile for unnamed pursuer.
- Cinderfang caused Ursula’s death; grief reawakened at lair S22 and Ember’s Rest S67. After Cinderfang dies Jonks wants to find and kill former necromancer master, struggling to find purpose. Damien encourages him S64.
- JJ created from corpse S17 (player); Wiley remembers demon source, exact initial form/timing uncertain. S24 reunion after earlier cavern collapse confirms same tanarukk, loyal and affectionate; “JJ” possible true-name handle, no unconditional resummoning rule. Separate S65 permanent mark for JJ and forehead mark for Jonks; precise effects unknown. Death S74 during Nightwalker encounter, cause unknown. Sherlock Bones retained after freeing Char S67, ongoing animation unknown; KJ/JK are Kona's reanimated body (KJ probably Kona Junior, JK expansion unknown), consumed S50, not another character.
- S75 Fox offers opportunity to see JJ again, terms/no acceptance or soul destination unknown. Hand consumed and reattached to opposite arm; S76 grows fur/whiskers and fox-like limb, counters Wynn's resurrection of unidentified leader. S77 Frell marks neck, etches inscription denouncing Fox, replaces limb nub with raven wing, redistributes hands, second raven head. S78 now devoted to Raven Queen, but no mechanical race change, verified complete cleansing, direct Queen intervention or her release. Source is Emily's contemporaneous account and recap; exact transformation mechanics unverified.

## Additional Details


**Level history (OOC):** Joined at level 12 in Session 16; level 13 at the Session 37 checkpoint; working level 14 in Batch 14 (exact award unverified); level 16 at the Session 57 split.

### Unique Abilities

**Build (OOC):** Level 17 Kobold Necromancy Wizard, confirmed in S78 recap. Raven-like presentation and earlier fox-like changes are transformational history; no new mechanical race, permanent stat change or shapechanging feature is inferred. JJ and JK are companion continuity (Pass 5); do not derive a new statblock from the visual changes.
- [[Campaigns/Sands of Desolation/Other/Necrotic Focusing Stone|Necrotic Focusing Stone]] probably the ruby stolen S49; current damage/DC effects uncertain. Genuine deck draws are historical evidence, not a complete list of resolved mechanics.

### Inventory

- [[Campaigns/Sands of Desolation/Other/Necrotic Focusing Stone|Necrotic Focusing Stone]] — likely stolen ruby; exact damage/DC unknown.
- [[Campaigns/Sands of Desolation/Other/Jonks's Efreeti Bottle|Jonks's Efreeti Bottle]] expended S50; [[Campaigns/Sands of Desolation/Other/Necroegg|Necroegg]] retrieved by Ozzy S75; subsequent custody uncertain. Deck and coin effects remain unresolved.

> [!note]- Additional character art
> **Character sketch**
> ![[z_Assets/Sands of Desolation/Jonks Sketch.jpg|360]]

> [!warning]- Stage 2 — restricted supplemental evidence
> July 9, 2026 contemporaneous notes for [[Skull and Bones]] report growing fur, whiskers and a fox-like limb at his arm stump; he countered Wynn’s attempted resurrection of a battlefield leader. Exact transformation mechanism and leader’s identity remain unknown. These are historical changes, not the current raven-like form.

> [!note]- Historical character metadata (OOC)
> Earlier alignment field: **Neutral Good**. Unverified legacy classification, not a current confirmed alignment.

**Inventory and mechanics:** original S17 Fox coin effect unknown, distinct from others. S30 genuine deck draws Vizier/Void/Knight/Rogue/Key recorded but actual effects remain unresolved; continued participation not proof of specific exception. Efreeti Bottle expended S50. Necrotic Focusing Stone likely the stolen ruby, retention player recollection; exact damage/DC mechanics unknown. Necroegg acquired S74, retrieved by Ozzy S75, subsequent custody uncertain; nickname not proof an egg. Current mechanical race Kobold, level 17 Necromancy Wizard; raven-like appearance separate.
