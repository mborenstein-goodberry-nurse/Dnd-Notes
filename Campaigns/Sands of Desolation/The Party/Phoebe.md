---
type: Creature
subtype: PC
date: 04-03-2026
campaign: Sands of Desolation
world: Astodan
summary: Water Genasi Way of Mercy monk with blue tattoos and a fungal condition; follower of the God of the Deep.
status: Active
aliases:
- Phoebe Thalasso
tags: []
attitude: Helpful
alignment: null
statusAsOf: '[[Lich, Please]]'
player: Emily
race: Water Genasi
class: '[[Monk]]'
subclass: '[[Way of Mercy]]'
level: 17
home: null
location: '[[Hallowed Bastion]]'
affiliations: []
relations:
- person: '[[Leshy]]'
  type: Companion
  certainty: Confirmed
- person: '[[God of the Deep]]'
  type: Divine patron
  certainty: Confirmed by Phoebe’s testimony
- person: '[[Worlds/Astodan/People/Alathrax|Alathrax]]'
  type: Spouse (reported)
  certainty: Couple confirmed by Emily S57; marriage recalled by Mason, not independently verified
image: '[[z_Assets/Sands of Desolation/Phoebe Sketch.jpg]]'
party: Material Plane
startingLevel: 16
---
# Phoebe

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



Water Genasi monk with blue tattoos and a fungal condition; follower of the God of the Deep.

Her deity temporarily transfers from her amulet into the body of the undead kraken in S89; the transformed entity departs its containment. Continued function of the amulet and the deity’s ultimate form are unknown.

## Background & History



Describes an underwater community destroyed in a conflict with a genie claiming to be their ancestor; the aftermath spread fungus across her body. She encountered her deity later, and says his protection now prevents the fungus killing her.

Her deity continues to communicate through her amulet and directs her deeper into the Necropolis. Her private interactions and the reports about Alathrax are preserved below, not assumed to be group knowledge.

## Personality & Motivations



Seeks to give imprisoned souls rest and cares deeply for her treant companion [[Leshy]], whom she affectionately calls her son. She presses deeper into the Necropolis to reach him.

Treats Leshy as her beloved son (an affectionate description of her companion, not a separate child). Protecting him motivates her immediate charge into the arena.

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

- **[[Diamonds are a Girl's Best Friend]] (Session 59):** Participates in the shopping and lore encounters in Crownsburrow.

- **[[All the Homies love Garth the Guild Guard]] (Session 58):** Introduces [[Leshy]]. Isabelle senses divine power in her amulet and Alathrax’s trident; Phoebe clarifies her god was not involved in killing the genie.

- **[[Diamonds are a Girl's Best Friend]] (Session 59):** Seeks release for souls trapped in gems. Zorth recognizes her amulet and refuses a tattoo; she accepts a Ring of Free Action and refined beholder pint. The patron’s private responses are not necessarily shared knowledge.

- **[[Collin Fucks Me In-Game]] (Session 62):** Revives fallen allies and removes Diane’s stunned condition. Reports that divine aid is coming; a tentacled entity intervenes and Collin retreats. Attribution to her deity is supported, exact identity uncertain.

- **[[Hit the Ground Running]] (Session 68):** Travels with the group to Griffin Home; leaves [[Leshy]] with the horses at the stable before entering the castle. Witnesses the Red Queen’s revelation.

- **[[Corrupted Castle Calamity]] (Session 69):** Uses Stunning Strike (**DC 18 [[Constitution]] saving throw**) and demonstrates charm immunity in the encounter; source of immunity not established.

- **[[What Goes Up, Must Come Down]] (Session 70):** Provides ranged healing to Weary and lights both concealed-door braziers with radiant strikes, enabling Isabel’s rescue.

- **[[Telephone with Emily (Missed Session)]] (Session 71):** Leaps through the castle window onto a manticore, helps clear hostiles, removes a spine from BearCrest along with a fragment of bone, and investigates it with Isabelle.

- **[[Old Friends, New Allies|Old Friends, New Allies]] (Session 79):** Helps the cursed brothers escape Griffin Home and travels to Sparrow. OOC correction: Phoebe is a genasi; the earlier Sea Elf label was an archival error, not a transformation. Subtype was not yet established at Session 79; confirmed in Session 81.

- **[[All's Well That Ends Well]] (Session 80):** Investigates the family farm well and insists she saw nothing; her actual discovery is unknown to the party.

- **[[Penny in the Air...]] (Session 81):** Water Genasi explicitly identified; removes the water bubble around Weary’s head. Scouts ruined settlements and reaches a dune overlooking the Necropolis with Leshy. Privately consults her deity; the response indicates slow progress by an unspecified individual.

- **[[The Penny Drops]] (Session 82):** Supports the falling party from below with Leshy.

- **[[Anyone and Everyone]] (Session 84):** Escapes the Gelatinous Cube; uses the alias Daisy when speaking to Everyone.
- **[[The Scales Tip]] (Session 85):** Receives a temporary Charm of Animal Conjuring from the God of the Deep; stuns controlled Grayson and proceeds down the shrine stairs with Veldrin.

- **[[Mother's Wrath]]** — Frees [[Leshy]] from six chains across S87–88, heals Veldrin, discovers Leshy is being consumed internally (Medicine 27), and fights the priest after Leshy throws her toward its platform. Its death produces a flaming skull; Hisirdoux finishes it. Advances to **level 17** with the Material Plane party.

- **[[Krack a Lackin]] (Session 89):** Extracts and kills Leshy’s parasite, then transfers her deity into the undead kraken. The entity thanks her and begins its rebuilding, destroying its enclosure.
- **[[Experimental Gloryholes]] (Session 90):** Pulls Grayson back from the disinfection chamber, suffers **113 necrotic damage** crossing it and aids Diane against Experiment No. 3.

- **[[Campaigns/Sands of Desolation/Session Journal/Lich, Please|Lich, Please]] (Session 91):** Participates in the false lich battle. Leshy cannot fit through a doorway; precise position afterward not established. No further resolution of Leshy’s residual necrosis or Phoebe’s soul-gem objective; the prior permanent maximum HP loss remains established.

### Family, divine intervention and rescue
Alathrax and Phoebe are a confirmed couple; the owner recalls their marriage, retained as reported. Alathrax departed toward Astofen in S59. Leshy is her beloved treant companion, previously shrub-like; “son” is affectionate and does not identify a separate child.
- Her former underwater community was destroyed in conflict with a genie claiming ancestry; Cthulhu was encountered later, not established as the genie's killer. Her account attributes survival of her fungal condition to divine protection. The God of the Deep and Cthulhu are one profile (name spoken but not recognized); amulet and trident were associated with the same presence in S58.
- S62 tentacled intervention attributed to her deity, exact manifested form unconfirmed. S85 temporary charm; S89 host transfer to kraken temporary, no assumption of permanent undead form or destruction of amulet.
- S87–89: Leshy rescued, parasite extracted and killed; Emily confirms **26 maximum HP permanently lost**. No full recovery of necrosis proven. Zonk's attributed lead concerning casino soul coins and absolute sanctification by Sir Alabaster remains a lead, not completed soul release; death gems may assist, no acquisition confirmed.

## Additional Details


### Unique Abilities

**Build (OOC):** Level 17 Water Genasi Way of Mercy Monk (S88); prior Sea Elf label was an archive error, not a transformation. Stunning Strike in S69 demonstrates a DC 18 Constitution save at that encounter; no present save DC inferred. Encounter-specific immunities and divine manifestations do not establish additional classes or permanent traits.
- S85 temporary animal-conjuration charm: see Inventory; do not assume it remains available.
- S89 [[Leshy]] permanently lost 26 maximum HP; companion mechanics reviewed separately in Pass 5.

### Inventory


- [[Campaigns/Sands of Desolation/Other/Phoebe's Elemental Bracers|Phoebe's Elemental Bracers]] — unnamed elemental gauntlets incorporated into Bracers of Defense; mechanics incomplete, including attunement of the modified bracers.
- [[The Wanderer's Guide to the Multiverse/Treasure/Ring of Free Action|Ring of Free Action]] and **one pint of refined beholder fluid** (Session 59).
- Soul gems; precise historical quantity not established.

**Temporary blessing (S85):** [[Campaigns/Sands of Desolation/Other/Charm of Animal Conjuring|Charm of Animal Conjuring]] — three uses of 3rd-level Conjure Animals as an action, limited to amphibious or sea life. Likely expires at the next long rest; precise duration unconfirmed.

**[[Campaigns/Sands of Desolation/Other/Phoebe's Amulet|Amulet (S89)]]:** Still unnamed; deity transferred into the kraken at least temporarily. Do not assume the amulet was destroyed or that its remaining abilities are known. See the restricted December 16 clarification and linked amulet record for earlier doorway/vessel history and partial release.

> [!warning]- Stage 2 — restricted supplemental evidence
> Emily identifies Phoebe’s deity associated with the amulet as Cthulhu; the name was spoken in character but not recognized by the party. The amulet’s official item name and later powers remain unknown. Leshy’s 26 maximum HP loss is permanent. This does not establish full recovery from residual necrosis. [[Reconstruction/Sands of Desolation/Sources/DM & Player Clarifications/2026-12-14 Supplemental Text Clarifications - Owner Relay|December 14 owner-relayed clarifications]].

> [!note]- Historical character metadata (OOC)
> Earlier alignment field: **Chaotic Neutral**. Unverified legacy classification, not a current confirmed alignment.

> [!warning]- Private divine knowledge (OOC / individual)
> S85 deity reports skeletal creatures at sea in connection with Alathrax and gives instructions; his actual whereabouts and condition are not independently confirmed. S86 deity's power reportedly wanes away from the ocean. These are Phoebe's private interactions, not party-wide knowledge or universal deity mechanics. Retain the S81 private consultation and the S89 temporary transfer separately.

> [!warning]- December 16, 2026 — restricted player clarification (OOC)
> Emily identifies Phoebe’s patron, [[Worlds/Astodan/People/God of the Deep|God of the Deep]], as **Cthulhu**. In the earlier Cthulhu campaign, [[Worlds/Astodan/People/Alathrax|Alathrax]] was to serve as the deity’s vessel. The necklace he wore was intended as a doorway from Cthulhu’s imprisonment in another dimension into a vessel; Emily describes it as the same amulet now used by her characters. Phoebe fell in love with Alathrax and helped the earlier party stop the ritual rather than permit an Eldritch God to emerge through him.
>
> Emily reports that Cthulhu foresaw a larger catastrophe, tried to force his own freedom, and later acknowledged that coercion and mind control were not the right path. Phoebe and Alathrax now intend to reach [[Worlds/Astodan/Places/Astofen|Astofen]] to release him properly so he can aid them against the coming war. The S89 transfer into the undead kraken released only a fraction of his power, according to Emily; the full release has not occurred. This is private player-supplied history and character intent, not a new session discovery or shared party knowledge. The amulet’s formal name, precise portal mechanics, current powers and the host’s ultimate fate remain unknown. [[Reconstruction/Sands of Desolation/Production Supplemental Updates/2026-12-16 - Production Supplemental Update|December 16 Production supplemental update]].
