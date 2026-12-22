---
type: Creature
subtype: PC
date: 11-15-2026
campaign: Sands of Desolation
world: Astodan
player: Zach
race: '[[Satyr]]'
class:
- '[[The Wanderer''s Guide to the Multiverse/Classes/Druid/Druid|Druid]]'
- '[[The Wanderer''s Guide to the Multiverse/Classes/Barbarian/Barbarian|Barbarian]]'
subclass:
- null
- '[[The Wanderer''s Guide to the Multiverse/Classes/Barbarian/Path of the Totem Warrior|Path of the Totem Warrior]]'
level: 13
startingLevel: 12
status: Dead
attitude: Helpful
statusAsOf: '[[Campaigns/Sands of Desolation/Session Journal/Death of a Wanderer|Death of a Wanderer]]'
home: null
location: '[[Worlds/Astodan/Places/Sirvanna|Sirvanna]]'
affiliations: []
relations:
- person: '[[Worlds/Astodan/People/Evil Noisy Owlbear|Evil Noisy Owlbear]]'
  type: Original of hostile counterpart
  certainty: DM confirmed origin (Session 29)
- person: '[[Worlds/Astodan/People/Vigor|Vigor]]'
  type: Divine figure who granted blessing and guidance
  certainty: S32 and S34; no Chosen designation
aliases: []
summary: Satyr adventurer; first incarnation Barbarian, second Druid/Barbarian; died in Session 36 and was cremated in
  Session 38.
image: '[[z_Assets/Sands of Desolation/Noisy Owlbear.png]]'
tags: []
---
# Noisy Owlbear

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
> **Status:** `INPUT[inlineSelect(option(Active), option(Away), option(Departed), option(Retired), option(Missing), option(Presumed Dead), option(Dead), option(Player Departed), option(Unknown)):status]`
>
> **Home:** `=this.home`
>
> **Last Known Location:** `=this.location`
>
> **Aliases:** `INPUT[inlineList:aliases]`

## Description

A **satyr** adventurer played by Zach. The first Owlbear joined at working level 12 in Session 14, believed to be a Barbarian (Path of the Totem Warrior); he died in Session 16. The second appeared during or before the Sovereign encounter in Session 25 at working party level 13, Druid/Barbarian (Totem Warrior; Druid subclass and level split unknown), and died in Session 36. Displayed build and level describe the second adventuring incarnation.

These are two documented adventuring incarnations, not proof of a single uninterrupted personal identity. Exact nature of the relationship remains unresolved; see restricted clarification below.

## Background & History

**First incarnation (S14–16):** Joined the company at the Voluptuous Breasts tavern in New Phyrexia, helped seek the Phantom Blades, and was killed in the Wastes.

**Second incarnation (S25–36):** Appeared during or just before the Sovereign confrontation. Wiley recalls Owlbear fighting through Hell during the temporary planar merger; whether this was a return of the first person, a new incarnation, or a different individual is unknown. The second adventurer explored the Infinite Mausoleum, received Vigor’s blessing and died after touching the joined hemispheres in Session 36. Cremated S38.

**Legacy:** Wiley tentatively recalls Machaimia as a religion Owlbear founded; its doctrine, membership, official settlement name and exact relationship to Meshites remain unconfirmed. [[Worlds/Astodan/People/Evil Noisy Owlbear|Evil Noisy Owlbear]] is a distinct hostile counterpart originating from the S29 surge, not simply the first incarnation.

## Personality & Motivations

His recorded actions show a willingness to experiment with magic and unfamiliar objects, improvising solutions and sometimes taking serious risks. He has also tried to protect or rescue companions, including Weary and Jingles, and has prayed for the slain elves in the Mausoleum. His private motives and earlier personal history remain unknown.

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

- **[[Campaigns/Sands of Desolation/Session Journal/Blueberry Weary|Blueberry Weary]]:** Introduced as a new adventuring character (player: **Zach**, also [[Campaigns/Sands of Desolation/The Party/Grayson|Grayson]]'s player). Met the company at the Voluptuous Breasts tavern in [[Worlds/Astodan/Places/New Phyrexia|New Phyrexia]] and attempted to guide the search for the [[Worlds/Astodan/Organizations/Phantom Blades|Phantom Blades]]; whether he knew the route was unclear.
- **[[Campaigns/Sands of Desolation/Session Journal/The Session of Surge|The Session of Surge]]:** Helped move [[Campaigns/Sands of Desolation/The Party/Weary|Weary]] during his Wild Magic complications and attempted to help him breathe with a helmet and smith’s tools. His peyote pouch became a catalyst for further surges. A tread merchant accepted his **acorn** as payment for replacement caravan treads. Later surges created a duplicate, briefly transformed the duplicate into a turtle, and gave the original a fire aura and fire resistance. Some effects persisted toward the interlude; do not assign exact end times without evidence.

- **[[Campaigns/Sands of Desolation/Session Journal/A Deal Broken|A Deal Broken]] — Final journey:** Helped recruit [[Campaigns/Sands of Desolation/The Party/Jonks|Jonks]] in a potion shop, lifted the caravan to fit its treads, and attempted to guide the party through [[Worlds/Astodan/Places/The Wastes|the Wastes]], where it lost its way. He picked up [[Campaigns/Sands of Desolation/The Party/Diane|Diane]]’s discarded note from [[Worlds/Astodan/People/Pleasure|Pleasure]] but saw only a blank page. During the pursuit by a towering skeletal creature near Foo Fighter territory, Owlbear charged into the storm, used [[The Wanderer's Guide to the Multiverse/Spells/Gust of Wind|Gust of Wind]] against the foe, and was killed. **The player confirms his death was actual, not merely an apparent defeat.** At the time of his death in Session 16, his last documented location was in the Wastes near the territorial boundary; the precise spot is unknown.

- **[[Campaigns/Sands of Desolation/Session Journal/Sovereign Fight|Sovereign Fight]] (Session 25):** Returns during or just before [[Worlds/Astodan/People/The Sovereign|the Sovereign]] confrontation despite his confirmed earlier death. Wiley later clarified that Owlbear fought his way through Hell while the planes were temporarily merged. The exact mechanism, continuity of identity and what he told the party remain unknown; do not label this a confirmed resurrection. The profile is Active at this checkpoint for the second adventuring incarnation. This does not erase the earlier actual death or establish personal identity or resurrection.
- **[[Campaigns/Sands of Desolation/Session Journal/Sovereign Fight Part 2|Sovereign Fight Part 2]] (Session 26):** Summoned a spirit bear to assist with healing, was struck by a dark blast and by [[Campaigns/Sands of Desolation/Other/Arthur Morgan|Arthur]] (motive unknown), and suffered a reported Strength reduction. Helped [[Campaigns/Sands of Desolation/The Party/Weary|Weary]] remove the life-associated [[Campaigns/Sands of Desolation/Mysteries/The Hemisphere of Gideon|engine hemisphere]] and survived the fight.
- **[[Campaigns/Sands of Desolation/Session Journal/Leaving the Battlefield|Leaving the Battlefield]] (Session 27):** Helps handle one dangerous [[Campaigns/Sands of Desolation/Mysteries/The Hemisphere of Gideon|engine hemisphere]] and continues with the company out of the [[Worlds/Astodan/Places/Luciferian Caldera|Caldera]].
- **[[Campaigns/Sands of Desolation/Session Journal/To the Infinidungeon!|To the Infinidungeon!]] (Session 28):** Accompanied the expedition through the goblinoid settlement, where signs referred to Machaimia; Wiley tentatively associates it with a religion Owlbear started. [[Campaigns/Sands of Desolation/The Party/Jingles|Jingles]] briefly transformed him into a baboon with [[The Wanderer's Guide to the Multiverse/Spells/Polymorph|Polymorph]]. Helped [[Campaigns/Sands of Desolation/The Party/Mirage|Mirage]] solve the entrance riddle according to Zach’s notes. The orb interaction near the Session 28–29 boundary is not precisely dated.

- **[[Campaigns/Sands of Desolation/Session Journal/Infinidungeon Explorers|Infinidungeon Explorers]] (Session 29):** Altered dungeon selection with the orb, killed two unidentified opponents during the [[The Wanderer's Guide to the Multiverse/Bestiary/Dracohydra|Dracohydra]] fight, and discovered magical seeds and dirt with [[Campaigns/Sands of Desolation/The Party/Isabelle|Isabelle]]. A bad Wild Magic surge after snorting an unidentified substance produced [[Worlds/Astodan/People/Evil Noisy Owlbear|Evil Noisy Owlbear]].
- **[[Campaigns/Sands of Desolation/Session Journal/A Fucking Hydra of all Things...|A Fucking Hydra of all Things...]] (Session 30):** Killed the [[The Wanderer's Guide to the Multiverse/Bestiary/Dracohydra|Dracohydra]]; attempted CPR and held [[Campaigns/Sands of Desolation/The Party/Jingles|Jingles]] upside down after he choked on plant ooze; found [[Campaigns/Sands of Desolation/Other/Pot of Awakening|Pot of Awakening]] and was attacked by [[Campaigns/Sands of Desolation/The Party/Jonks|Jonks]] after his double’s deception.
- **[[Campaigns/Sands of Desolation/Session Journal/We Be Fishing|We Be Fishing]] (Session 31):** Threw [[Campaigns/Sands of Desolation/The Party/Mirage|Mirage]] overboard and began fishing. Attacked the [[The Wanderer's Guide to the Multiverse/Bestiary/Aboleth|Aboleth]] (nicknamed Dave) with his bow, and lassoed [[Campaigns/Sands of Desolation/The Party/Jingles|Jingles]] after his mermaid-like transformation. Found the [[Campaigns/Sands of Desolation/Other/Bag of Beans|Bag of Beans]] with [[Campaigns/Sands of Desolation/The Party/Isabelle|Isabelle]] and planted one bean, raising a pyramid; attacked the [[The Wanderer's Guide to the Multiverse/Bestiary/Mummy Lord|Mummy Lord]] inside. Isabelle retained the remaining beans.
- **[[Campaigns/Sands of Desolation/Session Journal/A Rest Before Battle|A Rest Before Battle]] (Session 32):** Encountered [[Worlds/Astodan/People/Vigor|Vigor]] in green armor and a bull helm and received the Blessing of Heroism; mechanics unknown. Teleported to the guard barracks in the ruined elven city, attempted to gag [[Campaigns/Sands of Desolation/The Party/Weary|Weary]] during a Wild Magic surge, prayed for the slain elves, and suspected [[Worlds/Astodan/People/The Curator|The Curator]] was corrupted.

- **[[Campaigns/Sands of Desolation/Session Journal/A Whole Thang|A Whole Thang]] (Session 34):** Performs a symbolic burial for [[Campaigns/Sands of Desolation/The Party/Mirage|Mirage]] and [[Campaigns/Sands of Desolation/The Party/Jingles|Jingles]], receives guidance from [[Worlds/Astodan/People/Vigor|Vigor]], draws Comet (modified effect unknown), finds [[Worlds/Astodan/People/Sprout|Sprout]] in the cart and marks a pillar for his tribe.

- **[[Campaigns/Sands of Desolation/Session Journal/Into Sirvana|Into Sirvana]] (Session 35):** Works in [[Worlds/Astodan/Places/The Hellton|the Hellton]] mines, smokes peyote and experiences a Wild Magic vision of [[Campaigns/Sands of Desolation/Other/Damien Castellanos|Damien]] on a balcony, [[Campaigns/Sands of Desolation/The Party/Isabelle|Isabelle]] below, and a crash. Persuades the party to investigate the vision.

- **[[Campaigns/Sands of Desolation/Session Journal/Death of a Wanderer|Death of a Wanderer]] (Session 36):** Touches the [[Campaigns/Sands of Desolation/Mysteries/The Hemisphere of Gideon|joined hemispheres]] and suffers fatal damage; [[Campaigns/Sands of Desolation/The Party/Ozzy|Ozzy]] pulls the artifact away, but [[Campaigns/Sands of Desolation/The Party/Diane|Diane]]’s revival attempt fails. His spirit is reported to have moved on to the bear spirit.

- **[[Campaigns/Sands of Desolation/Session Journal/Burn that shit|Burn that shit]] (Session 38):** The party lays his body to rest by cremation with peyote, without his axe. Several companions experience Wild Magic.

- **[[Campaigns/Sands of Desolation/Session Journal/All the Homies love Garth the Guild Guard|All the Homies love Garth the Guild Guard]] (Session 58, posthumous):** [[Campaigns/Sands of Desolation/The Party/BearCrest|BearCrest]] receives an axe formerly belonging to Owlbear through Thornwick’s intervention; tracks the hostile counterpart by scent. Exact axe identity and which incarnation formerly held it remain uncertain. No proof they personally knew each other or that the axe is the sacred relic. The counterpart’s S71 killing of BearCrest is not a return of either earlier adventurer.

**Spiritual distinction:** [[Worlds/Astodan/People/Vigor|Vigor]] granted a blessing and guidance (S32/S34), not a Chosen designation. The bear spirit reported at the second death is not identified as Vigor or BearCrest’s ancestors.

## Additional Details

### Historical builds (OOC)

- First incarnation: Satyr, working level 12, Path of the Totem Warrior Barbarian; apparently single-class, exact sheet unverified. Actual death S16.
- Second incarnation: returned S25 at working level 13 (the displayed level), Druid / Path of the Totem Warrior Barbarian. Druid subclass and split unknown. Dies S36; cremated S38. Owner's recollection of Zach distinguishing the two is retained as qualified evidence. Neither a confirmed resurrection nor the S29 hostile counterpart is inferred.
- Demonstrated spirit bear healing (S26), temporary fire aura/resistance and duplicate changes (S15), and Gust of Wind (S16); no permanent repertoire or additional class inferred. Vigor's Blessing of Heroism (S32) and guidance are evidenced but exact mechanics remain unknown; Comet card (S34) modified effect unknown. See specific historical events and the peyote mechanic below.

### Historical inventory

- Peyote pouch, bow; acorn used as payment for caravan treads (S15, contemporary written evidence). Quantity and remaining stock unknown.
- [[Campaigns/Sands of Desolation/Other/Pot of Awakening|Pot of Awakening]] discovered S30; [[Campaigns/Sands of Desolation/Other/Bag of Beans|Bag of Beans]] shared discovery S31, one planted, Isabelle retained remaining beans.
- Axe omitted at S38 cremation; an axe formerly belonging to Owlbear reached BearCrest S58 via Thornwick. Identity, incarnation and relation to sacred relic unknown.

**Return explanation (Wiley retrospective, November 2026):** Owlbear **fought his way through Hell** during the temporary planar merger. This is the DM's recollection, not a confirmed portal spell, resurrection mechanic or proof that every companion learned the details in-character.

### Unique Abilities — Peyote-induced Wild Magic

Each hit triggers random Wild Magic. Smoking three times in a day introduces a risk of exhaustion (DM confirmed, November 30, 2026); exact roll and subsequent thresholds not established.

> [!warning]- ✧ OOC Class Clarification
> Player confirms both incarnations used Path of the Totem Warrior; first believed pure Barbarian, second Druid/Barbarian. Druid subclass and level split unknown.

> [!warning]- Stage 2 — restricted supplemental evidence
> Globby Glore was the crossed-out signage; Machaimia is the replacement lettering and is tentatively recalled by Wiley as an Owlbear-founded religion. Meshites is what the residents called themselves. No confirmed official settlement name or equivalence of these terms.

> [!warning]- ✧ Historical identity clarification (restricted OOC)
> Owner recalls Zach saying the two Owlbears before the first death and after the return were different Owlbears; this is Mason’s recollection, not a direct recording/message from Zach. It might denote different builds, incarnations or distinct people. Preserve one profile with separated histories and second-incarnation metadata pending clarification; no confirmed reincarnation or resurrection, and no automatic three-way identity with the separate S29 counterpart. Owner intends to clarify with Zach later; not a blocker for Grand Review.
