---
type: Creature
subtype: PC
date: 04-03-2026
campaign: Sands of Desolation
world: Astodan
summary: Elf adventurer, devotee of Aerdrie Faenya (wind goddess) and companion of Boofie.
status: Active
aliases:
- Veldrin Demos
tags: []
attitude: Helpful
alignment: null
statusAsOf: '[[Lich, Please]]'
player: Dalton
race: '[[Elf]]'
class:
- '[[Fighter]]'
- '[[Cleric]]'
subclass:
- '[[Champion]]'
- '[[War Domain]]'
level: 17
home: null
location: '[[Hallowed Bastion]]'
affiliations: []
relations:
- person: '[[Boofie]]'
  type: Companion
  certainty: Confirmed
- person: '[[Worlds/Astodan/People/Aerdrie Faenya|Aerdrie Faenya]]'
  type: Deity worshipped
  certainty: S58, S81 and S89
image: '[[z_Assets/Sands of Desolation/Veldrin.jpg]]'
party: Material Plane
startingLevel: 16
---
# Veldrin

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
> *Artwork by Dalton.*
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



Elf adventurer, Champion Fighter and War Domain Cleric (one Cleric level, confirmed by Dalton), devoted to **Aerdrie Faenya**, the goddess of the wind as described by Dalton, and companion of [[Boofie]].

At the S89 checkpoint his deity grants him the **[[Chef]] feat** following a near-death experience. He can communicate mentally with Boofie; the source of apparent telepathy with other party members remains unconfirmed.

## Background & History



Returns from Shadows Over Mourn; survived a Fey battle, spent time in a cave and has experience of warfare. Found Boofie in an abandoned castle; has cared for earlier generations of his companions.

## Personality & Motivations



Encourages Thornwick to seek his son.

He urges swift action to unite the Griffin Empire against the planar threat, pressing onward despite Diane’s caution. His companion [[Boofie]] helps guide the horses.

His enthusiasm for pastries overcomes his caution at the deserted stalls.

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

- **[[All the Homies love Garth the Guild Guard]] (Session 58):** Introduces [[Boofie]], who attempts to heal Diane’s scars and later helps her descend safely after Reverse Gravity.

- **[[What the hell happened at Tangambalanga]] (Session 60):** Explores the tower and is possessed by a spectral tiefling; initial party awareness uncertain.

- **[[Battle for Weary's Keep]] (Session 61):** Freed from possession; kills the possessing ghost and Wraith King. Remarkable Athlete supports Champion Fighter.

- **[[Hit the Ground Running]] (Session 68):** Advocates haste, suffers red-moon hallucinations and disadvantage on ability checks; [[Weary]]’s [[True Seeing]] removes both. Corroborates the Red Queen’s concealed appearance.

- **[[Corrupted Castle Calamity]] (Session 69):** Uses bow blinking and explicitly invokes War Priest for a bonus attack; his bow’s exact properties were not known at that checkpoint; see later clarification below. Dalton subsequently confirms the War Domain Cleric multiclass. Biara’s Chainshot hits him and [[Boofie]].

- **[[What Goes Up, Must Come Down]] (Session 70):** Uses Action Surge and bow attacks to deal **166 damage**, defeating Biara. Takes Jimminey’s exoskeleton head and banjo, gives Biara’s locket to Diane, and offers Goose a vacant place in the party.

- **[[Telephone with Emily (Missed Session)]] (Session 71):** Feels watched on the castle stairs with BearCrest; follows Boofie as the moth flees. Joins the street battle.

- **[[All's Well That Ends Well]] (Session 80):** States he is approximately 400 years old. Encounters a radiant octopus in Arthur’s family well, receives a temporary blessing, and parleys with a skeleton serving Xerac and devoted to Skeletor. Receives the [[Unidentified Magical Tricorn Hat]]. Boofie reports an unseen follower.

- **[[Penny in the Air...]] (Session 81):** Permanently gives up the ability to summon his air elemental myrmidon in exchange for Aerdrie Faenya’s assistance with the balloon. The elemental’s name is forgotten. Retains the identified tricorn hat; Boofie is swept away.

- **[[The Penny Drops]] (Session 82):** Reunites with Boofie and uses his bow teleport to land safely. Mentions an image involving his child from roughly 400 years earlier; this was new information to the party. Details unestablished.

- **[[Daniel's Last Session]] (Session 83):** Questions Grayson’s allegiances after his return.
- **[[Anyone and Everyone]] (Session 84):** Escapes the cleaner with his bow-linked teleportation; discovers the wind is blocked from this level.
- **[[The Scales Tip]] (Session 85):** Helps deceive the patrol, destroys both death crystals and crosses the bridge with Boofie using his arrow-linked teleportation; descends with Phoebe. The DM reiterates that Boofie accompanies his teleportation (A49 TXT 161–163; also A47 TXT 309–317). Exact properties were unconfirmed at that checkpoint; see later clarification below.

- **[[Mother's Wrath]]** — In S87 eats a fresh blueberry-blackberry pie that restores HP, then enters the arena, uses two Arrows of Slaying (probably [[Arrows of Undead Slaying]]), and is downed. Phoebe heals him for 15 HP in S88. Exposed skin still appears elvish; consequences of the possibly contaminated pie remain unknown. Advances to **level 17** with the Material Plane party.

- **[[Krack a Lackin]] (Session 89):** Gains Chef; investigates suspected elixir exposure with Diane. No active transformation detected, precautions taken; future effects unverified.
- **[[Experimental Gloryholes]] (Session 90):** Touches Everyone and alone sees its many tiny teeth; crosses the security chamber using his bow’s teleportation and defeats Experiment No. 3.

- **[[Campaigns/Sands of Desolation/Session Journal/Lich, Please|Lich, Please]] (Session 91):** Telepathic contact with Anyone produces screaming voices; resists fear with **Wisdom save 19**. Expends both [[Arrows of Undead Slaying]]. Delivers the decisive arrow against the false lich, correcting initially omitted weapon damage.

### Personal history and personal mysteries
Returns from Shadows Over Mourn after prior warfare and the Fey cave experience; history of previous generations of companions, not a confirmed exact lineage. Supports alliance efforts and encourages Thornwick. S82 image of his child from roughly 400 years before is a report, not a firm child identity or new profile.
- Boofie (she/her) enlarges and shares a mental link with Veldrin. After S81 separation they reunite S82; she accompanies his demonstrated arrow-linked teleportation. Do not assume the same source for party telepathy. S81 Aerdrie Faenya provides winds in exchange for permanently relinquishing the air elemental myrmidon; Veldrin's interpretation of the smoke goddess is not confirmed Wasabi whereabouts.
- S80 skeletal envoy: refers to Xerac as master and devotion to Skeletor; Veldrin refuses to join undead, intending to draw Xerac out. The tricorn hat has a harmful mental effect; exact curse and intent unknown.
- S87–90: possible Elixir of Undeath exposure, no confirmed transformation. Veldrin's private perception of Everyone's teeth (S90) and an unidentified follower remain separate mysteries. No identity assigned to follower or a new familiar.

## Additional Details



### Unique Abilities

**Build (OOC):** Level 17 Elf; working Champion Fighter 16 / War Domain Cleric 1 (one cleric level confirmed by Dalton; exact fighter level derived from total). Advanced with Material Plane group S88. [[Chef]] feat established. Boofie's mental link, enlargement and arrow-linked teleportation accompaniment are observed; party-directed telepathy is from the [[Telepathic]] feat, confirmed in Dalton’s later clarification. Dalton describes nearly dying in the catacombs as its narrative origin; Boofie’s link remains distinct. Air elemental myrmidon summoning permanently relinquished S81. Suspected Elixir of Undeath exposure remains an unresolved possibility, not a new trait.

### Inventory

- [[Campaigns/Sands of Desolation/Other/Veldrin's Blink Bow|Veldrin's Blink Bow]] — **+2 bow** with **3 charges per long rest**, used to teleport to the point where an arrow lands. Boofie’s accompanying teleport is an existing DM allowance, not an established general passenger mechanic.

**Artwork:** Dalton’s `Veldrin.jpg` supplied by Mason and embedded in the infobox.

**Subclass and deity:** Dalton confirms one level of War Domain Cleric (his wording: “Warpriest cleric”), corroborating War Priest in A33 and A34. He names the goddess “Aerdrie Faynea”; conventional spelling Aerdrie Faenya used here, campaign-specific spelling not separately verified. At level 17, the approved working distribution is Champion Fighter 16 / War Domain Cleric 1, derived from the confirmed one Cleric level and total level; no further multiclass evidence. *Source: [[2026-12-11 Batch 21 Dalton Supplemental Clarifications]].* **Inventory additions:** Jimminey’s discarded head and banjo (S70).

**Inventory / ability change (S81):** [[Campaigns/Sands of Desolation/Other/Unidentified Magical Tricorn Hat|Unidentified Magical Tricorn Hat]] retained; ability to summon the air elemental myrmidon permanently relinquished. Exact name and hat properties unknown.

**S89–91 abilities / inventory:** [[Chef]] feat confirmed; [[Telepathic]] feat confirmed by Dalton’s December 16 reply, separate from Boofie’s link. Dalton confirms that [[Campaigns/Sands of Desolation/The Party/Thornwick|Thornwick]] received the [[Belt of Giant Strength|Belt of Stone Giant Strength]], **not Veldrin**. Both arrows of undead slaying were expended in S91. Dalton does not know any conclusive consequence of the suspected [[Elixir of Undeath]] exposure; do not infer transformation or cure. Source: [[Reconstruction/Sands of Desolation/Grand Campaign Review/Supplemental and Deferred Evidence Disposition Register|owner-relayed Dalton clarification, December 16, 2026 (DAL-01–04)]]; [[Reconstruction/Sands of Desolation/Live Session Records/Session 91 - Reconstruction Record|Session 91 reconstruction record]].

> [!note]- Historical character metadata (OOC)
> Earlier alignment field: **Lawful Good**. Unverified legacy classification, not a current confirmed alignment.
