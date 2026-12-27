---
type: Creature
subtype: PC
date: 04-09-2026
campaign: Sands of Desolation
world: Astodan
player: Mason
race: '[[Tiefling]]'
class:
- '[[Sorcerer]]'
- '[[Cleric]]'
subclass:
- '[[Wild Magic - Revised]]'
- '[[Trickery Domain]]'
level: 17
startingLevel: 9
status: Active
statusAsOf: '[[Lich, Please]]'
home: '[[Tangambalanga]]'
location: '[[Hallowed Bastion]]'
affiliations: []
relations:
- person: '[[Ernon Quest]]'
  type: Father
  certainty: Confirmed
- person: '[[Divari Quest]]'
  type: Mother
  certainty: Confirmed
- person: '[[Havoc]]'
  type: Former soul-consuming adversary; released during Hero's Bane exchange
  certainty: Confirmed
- person: '[[Diane]]'
  type: Wife
  certainty: Confirmed
- person: '[[Warrick]]'
  type: Younger brother
  certainty: Confirmed
- person: '[[Wonder]]'
  type: Sister-in-law
  certainty: Confirmed
- person: '[[Worlds/Astodan/People/Lunitari|Lunitari]]'
  type: Divine patron
  certainty: S58 public disclosure; private instructions remain private
- person: '[[Buster]]'
  type: Has imp companion
  certainty: Confirmed by player review (Session 31)
- person: '[[Blinky]]'
  type: Has blink dog companion
  certainty: Confirmed
- person: '[[Worlds/Astodan/People/Gavin Aceso|Gavin Aceso]]'
  type: Father-in-law
  certainty: Confirmed marriage and established trust; no assumption of Joseph acquaintance
- person: '[[Worlds/Astodan/People/Dawn|Dawn]]'
  type: Shared caravan horse companion
  certainty: Confirmed; left safely at Western Border Gate S81
- person: '[[Worlds/Astodan/People/Dusk|Dusk]]'
  type: Horse companion; primary caretaker
  certainty: Confirmed; left safely at Western Border Gate S81
- person: '[[Worlds/Astodan/People/Collin Moore|Collin Moore]]'
  type: Adversary who deliberately lured him into the corrupted keep
  certainty: Observed S60/62; wider motives and employer not established
aliases:
- Weary Quest
- Weary Consistently Chaotic Oddball Quest
summary: Tiefling Wild Magic sorcerer and Trickery cleric of Lunitari, Diane’s husband and Lord Quest of Tangambalanga; currently
  reptilian in appearance after a surge.
image: '[[z_Assets/Sands of Desolation/Weary Quest.jpg]]'
tags: []
party: Material Plane
attitude: Helpful
---
# Weary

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

**Level history (OOC):** Starting level 9 (Session 0–1); historical level 13 at the Session 37 reconstruction checkpoint, based on shared party progression. Original character plan establishes level 9. Level 14 by October 17, 2025, not applied to July checkpoint. Working level 14 at Batch 14 (exact award session unverified).

The original character plan lists Weary as **Sorcerer 9 at the beginning of Sands of Desolation**.

Weary Quest is a tiefling sorcerer with innate Wild Magic, born into a prominent, quasi-noble metalworking family in [[Tangambalanga]], within the [[Griffin Empire]]. The family smelted and crafted fine goods; the heat tolerance associated with tieflings suited the work.

Weary uses the campaign-specific sorcerer subclass **[[Wild Magic - Revised|Wild Magic - Revised]]** from *The Dungeon Coach's DC Wild Magic Bundle* (v2.0). Rather than relying on standard 5e surge mechanics, this variant uses a deteriorating **Surge Die** for casting spells of 1st level or higher, Metamagic-enhanced surge risk, and a d300 surge table. Its subclass progression provides greater opportunities to shape or control surges. The full mechanical quick reference is in [[Weary - Character Reference]].

*Rules source: DC Wild Magic Bundle, v2.0, pp. 3, 5-9, 17 (user-provided PDF). These rules describe increasing instability during casting; Weary's childhood experience of suppressed, pent-up magic is player-established backstory rather than a feature specified by this PDF.*


At the S90 checkpoint, a Wild Magic surge changes his outward appearance to red scales, reptilian eyes retaining their original colors, a snout and a subtle lisp. No observed mechanical alteration or definitive duration; his Tiefling ancestry remains unchanged.

## Appearance & Personal Details

His original illustrated description depicts **purple skin, dark-blue hair, and curling horns behind his ears**. His natural left eye is blue; his right eye is red. The Havoc-related discoloration extends from his right hand and arm across his right chest. The older character design describes a silver-white shirt, blue vest, brown split-back coat for his tail, and a **family pendant: a gold-covered blood vial marked with a Q**. The document does not establish whether this is the same vial his father once used to manage surges.

His fidgeting, animated tail, flamboyant humor, and guardedness with strangers are emphasized in the old notes. His hobbies include card tricks, acting with *Disguise Self*, illusions, clothing and fashion, reading adventures, and gambling. His full name is **Weary Consistently Chaotic Oddball Quest**. These descriptions are sourced to the historic character design; the precise time each feature or habit arose is not independently dated.

*Source: original Google Docs information sheets, pp. 7–8.*

## Background & History

As a child, Weary enjoyed the ease and power of his magical ability, but his unpredictable surges posed risks to himself and others. His father, [[Ernon Quest]], experimented with a blood vial and other methods to manage the problem, eventually forbidding Weary from using magic at all.

His mother is [[Divari Quest]], and his father is [[Ernon Quest]]; the earlier contradictory parental-role label has been corrected by later confirmed family history.

A bitter rivalry developed between Weary and his younger brother, [[Warrick]]. During a fight between them, Warrick pushed their father aside when he tried to intervene. Weary accidentally unleashed years of pent-up magic in a catastrophic surge, scarring Warrick, breaking one of his horns, and warping part of the family home. Overwhelmed by guilt, Weary fled.

While traveling, Weary met [[Diane]] at a tavern; they began exploring the world together. He came to use magic more often despite the continuing surges, fearing that prolonged suppression could cause another devastating release.


## Personality & Motivations

Before meeting Diane, Weary enjoyed travel but feared taking responsibility. His guilt about injuring Warrick and his concern about the danger of uncontrolled magic remain central to his history. He uses magic proactively rather than suppressing it, despite the risk of individual surges.

His experience with [[Havoc]] made him reconsider how he lived. Marrying Diane marked a commitment to mutual protection, not the resolution of all his fears or family troubles.

The changes to the [[Griffin Empire]], where he grew up, trouble him. He seeks an audience with its queen and uses his magic to expose concealed markings and illusions.

> [!note]- Private obligation to Lunitari (S86)
> Demonstrate greater devotion, resume long-rest Religion checks, make greater use of Wild Magic, make her proud and stop dying. No specific mission assigned. See [[Part of the Ship, Part of the Crew]].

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






### Before the first campaign

Weary grew up in [[Tangambalanga]], where his family's craft and status gave him a privileged but troubled upbringing. His uncontrollable Wild Magic, the failed efforts to suppress it, and the fight that injured his brother [[Warrick]] led him to run away. He later met [[Diane]] and traveled with her.

### First Astodan-series campaign

During the mission in [[Resurgence|the Resurgence]], Weary found an exceptionally powerful sword containing [[Havoc]]. The entity whispered to him, urged harm, progressively consumed his soul, and prevented him from confiding in Diane. Weary could not rid himself of the weapon. During the final confrontation with Warrick, [[Wonder]] took the sword from Weary, leaving a red mark from his **right hand to his right eye**, understood as a scar upon his soul. Warrick's demon-summoning ritual instead produced massive necrotic spires across the world.

### Between campaigns — roughly one year

Weary and Diane married and lived for a time in [[Sun Home]]. Weary maintained written contact with his parents after having fled his family home, but their replies suddenly stopped. He and Diane returned to [[Tangambalanga]], discovered his family missing, and searched without success. They were subsequently summoned to [[Isabel's Castle]]. His family's fate was **still unknown at the start of Sands of Desolation**.

See [[Campaigns/Sands of Desolation/Session Journal/Session 0|Session 0]]. This foundation comes from the player's retrospective account (2026-11-05), not a recovered first-campaign transcript. Later revelations should be added in the sessions in which they were learned.

- **[[We Give a Celestial a Piss Kink]] (Session 4) — The hidden towers:** Weary cast *[[Dispel Magic]]* to expose the concealed [[Tower of Icarus]]. The corrupted magical wellspring triggered a harmful Wild Magic surge that summoned a hostile [[Glabrezu]]. Later, he attempted to join [[Arthur Morgan|Arthur]] and [[Cain]] in their antics around the imprisoned idol, but [[Diane]] stopped him.
- **[[A Second Session has Hit the Towers]] (Session 6) — Hemisphere and escape:** After [[Thornwick]] recovered the [[The Hemisphere of Gideon|hemisphere]], Weary cast *[[Nystul's Magic Aura]]* to conceal its magical signature. He used *[[Vortex Warp]]* to move [[Diane]] across a gap and his [[Astral Shard]] to reposition himself. He then cast twinned *[[Polymorph]]* so that he and Diane could attempt to rescue their falling companions as giant owls. Later, his *[[Mordenkainen's Private Sanctum]]* triggered a neutral Wild Magic surge during the cave camp.
> [!note]- Private encounter — Weary
> - **Session 6 — Private encounter with [[Lunitari|Lunitari]]:** Weary experienced an apparent future life with an older [[Diane]], then recognized that the scenario was false. The visitor revealed herself as [[Lunitari]], associated with magic, illusions, knowledge and trickery, and said she had answered his magical call. Weary objected to her impersonation of his wife. The DM explained out of character that the earlier neutral surge had attracted a **neutral patron**; the exact ongoing obligations and effects were not disclosed. Weary did **not** share the encounter with the whole party at this checkpoint.

> [!warning]- ✧ Reconstruction provenance (OOC)
> Lunitari's name was explicitly spelled out in recording segment B10 (Session 6); the canonical filename is `Lunitari.md`. The patron outcome is OOC mechanical context rather than a publicly known party revelation. No additional spells, subclass abilities, or permanent new character powers have been inferred. Evidence: B06–B07, B09–B10 and the approved journals.

- **[[We find Thornwick's Son]] (Session 13):** Created temporary leather treads for the caravan using [[Creation]] in [[The Wastes|the Wastes]]. His Wild Magic began behaving more unpredictably near the necrotic spire.
- **[[Blueberry Weary]] (Session 14):** A Wild Magic surge inflated him into a round ball. His normal purple coloration inspired the table's **"blueberry"** nickname.
- **[[The Session of Surge]] (Session 15):** Suffered several temporary surge effects including gills and an inability to breathe air; he ended his inflated form with [[Dispel Magic]]. Later gained **60-foot [[Truesight]]** and privately saw scars, tubing, machinery, and hidden equipment beneath [[Graves Hellborne]]'s illusory appearance. The Truesight was **still active at the close of Session 15**. It persisted through Session 15.5 and expired with the long rest preceding Session 16 ([[A Deal Broken]]).

> [!note]- Private encounter — Graves
> - **[[A Nice Chat with the Pirate King]] — Private conversation:** Still experiencing temporary Truesight, Weary observed that the concealed machinery beneath [[Graves Hellborne]]’s apparent form was **very clearly a life-support system**. Graves did not confirm that purpose verbally, and the reason he needs it or whether it provides **other functions or advantages** is unknown. During their discussion of [[The Necrotic Spires]], Weary personally knew that **his brother [[Warrick]] had cast the ritual**, having **witnessed it firsthand** in the earlier campaign. He intentionally **kept this knowledge from Graves**. Graves mentioned an uncorrupted living soul but did not identify it. The shorthand about Weary’s luck remains unexplained.
- **[[A Deal Broken]]:** A Wild Magic surge **accidentally deafened the party** during the storm pursuit. This was temporary scene-level disruption, not a continuing condition.
- **[[Session of Nat 20s]]:** Traveled with the group into Foo Fighter territory and investigated a devastated Outskirts settlement.

- **[[A Nice Chat with the Pirate King]] (Session 15.5) — Curse clarification:** Wiley identified the note about Weary's “converted luck” as a curse from [[Grayson]]. The player confirms the curse reverses the face value of a rolled die for **24 hours**, before normal bonuses (on a d20, 17 becomes 4). Its precise application time is unknown.
- **[[Travel & Lore for Weary]] (Session 19):** Reunited with his younger brother [[Warrick]] and discussed the missing parents, the alleged false Hell-gate bargain, and the lost sword. Offered to help Warrick if he found a way out of his pact.
- **[[Into the Fiery Butthole]] (Session 20):** Carried the [[The Hemisphere of Gideon|hemisphere]] into the [[Luciferian Caldera]] when the cart could not fit. Recognized [[Havoc's Sword]] in a flesh mound; attempted to restrain companions drawn toward it.
- **[[A Mound of Flesh]] (Session 21):** Was swallowed by the living mound and later healed by [[Diane]]. Took the recovered sword, felt the missing part of his soul, and apparently struck a bargain with its voice. The player **tentatively recalls** an exchange to free [[Havoc]] in return for regaining his soul and avoiding consumption. Fulfillment and exact terms are **unconfirmed**.

- **[[Away to the Caldera!]]:** While holding [[Havoc's Sword|Hero's Bane]], privately met [[Havoc]], who displayed the missing slice of Weary's soul and proposed release terms: additional soul fragments or killing [[The Sovereign|the Sovereign]]. No return of the fragment was documented in this encounter.
- **[[Free of the Sword]]:** After [[Grayson]] took Hero's Bane and vanished during a witnessed exchange, [[Havoc]] manifested before the party and Weary's missing soul fragment was **restored**. The precise bargain and Grayson's fate remain unknown.
- **[[A Soul of Light]]:** Confirmed he possessed his whole soul again, though some of the earlier red coloration remained. Used *[[Invisibility]]* on [[Worlds/Astodan/People/Luz|Luz]] during the crater-rim approach; her glow still marked the ground.

- **[[Leaving the Battlefield]] (Session 27):** Witnessed [[Wonder]] regain her body in [[The Sovereign|the Sovereign]]'s chamber. After leaving the [[Luciferian Caldera|Caldera]], she reunited with his brother [[Warrick]].
- **[[A Fucking Hydra of all Things...]] (Session 30):** Drew Throne from the genuine [[Campaigns/Sands of Desolation/Other/Deck of Many Things|Deck of Many Things]]. Standard effect grants a claim to a monster-held keep and enhanced Persuasion; location and possession not established.
- **[[We Be Fishing]] (Session 31):** Killed the [[Aboleth]] with [[Scorching Ray]] after lifting it into the air; acquired [[Buster]] through a Wild Magic surge.
> [!note]- Private encounter — Weary
> - **[[A Rest Before Battle]] (Session 32):** Received a second chance from [[Lunitari]]: take devotion seriously, cultivate magic and show her his best spell next meeting.

- **[[A Whole Thang]] (Session 34):** Experiences a Wild Magic surge while helping [[Noisy Owlbear|Owlbear]] after he sinks into the earth.

- **[[Into Sirvana]] (Session 35):** Travels through [[The Hellton|the Hellton]] and agrees to investigate [[Owlbear’s Vision of the Past|Owlbear’s vision]].

- **[[Death of a Wanderer]] (Session 36):** Finds a book of old lineages in the restricted library section; dispels its magic and a Wild Magic surge starts a fire. Recovery of the book is unconfirmed.

- **[[Duality of Mason]] (Session 37):** Discusses dwarven runecraft with [[Thrax]] and examines the magic-dampening hall.

- **[[Burn that shit]] (Session 38):** Experiences Wild Magic during the riot aftermath and Owlbear’s cremation.

- **[[We Invent Consent]] (Session 42):** Expelled from a bar; reason unknown.

- **Separate Wastes expedition:** A Wild Magic surge accidentally granted Thornwick a Wish, enabling him to escape a dangerous encounter and causing a lasting inability to undress. See [[Reconstruction/Sands of Desolation/Batch Records/Batch 12 - Reconstruction Record#Source 11|Wastes expedition]].
- **[[Highlander Rules]] (Session 40):** Escapes the escalating combat alongside Diane, using Dimension Door to evacuate Arthur’s shared-body companions unwillingly.

> [!note]- Private encounter — Weary
> - **[[We Forget Consent]] (Session 43):** Lunitari warns in a dream of a crossroads and a possible dragon attack, recommending that he bring [[Joseph Caldwell]] to the meeting.

- **[[Touching Kona's Wood]] (Session 44):** Invites Joseph to Helm; likely reveals the Omnomicon to Kona. His keep is placed in the northeastern Griffin Empire (player recalls Tangambalanga).

- **[[The Meetings Keep Dragon On]] (Session 45):** Arranges Joseph’s attendance and performs with Thornwick to draw the delegates’ attention.

- **[[When you mess with the Bean]] (Session 48):** Participates in the Helm encounter; level 14 is supported by the October 17 sheet and reminder.

- **[[The Whole Burrito]] (Session 49):** Recalls his land; visits [[Drinkie Pad]] with [[Diane]] and [[Wynn|Wynn Vozen]]. The original journal places his land in Draconia, but the player confirms [[Weary's Keep]] is in [[Tangambalanga]]; historical discrepancy retained in the session provenance.

- **[[Code Names for Gay Sex]] (Session 50):** Learns from [[Worlds/Astodan/People/Pong Lenis|Pong Lenis]] that records of [[Weary's Keep]] and its lands exist; becomes intoxicated and is retrieved by [[Isabelle]]. Existing keep location retained.

- **[[Campaigns/Sands of Desolation/Session Journal/Pong Lenis|Pong Lenis]] (Session 51):** Feeds raw chaotic magic to the [[Rejuvenation Engine]], restoring its motion and drawing it into orbit. Closes his magical vent after sensing that prolonged feeding might drain his life force or soul. A voluntary surge produces a second, draconic tail; duration unknown. Attempts to contact Damien and Warrick without reply.

- **[[Lore Galore]] (Session 52):** Acquires five [[The Fox's Cursed Coins]] from [[Zorth]]; becomes unwilling to relinquish them. Eventually removes all five and suffers **15 damage** (subsequently healed). Helps move the engine to [[Narci]]; it is transferred to an elemental attendant, not confirmed delivered to the tree. Recalls Havoc while learning the greater forces’ lore. Personal objective: [[Find Weary's Family]].

- **[[Let us Battle!]] (Session 53):** Uses transmuted acid Fireball against the northern siege force.

- **[[The Battle Rages On]] (Session 54):** Experiences a Wild Magic vision of [[Bastion]] falling and [[Worlds/Astodan/People/Bane|Bane]] before a necrotic rift in the [[Tree of Life]]. Good, bad or natural surge classification unknown. See [[Weary's Vision of the Tree of Life]].

- **[[Bring Back Bang!]] (Session 55):** Attempts to free [[Diane]] from domination using acid; summons a draconic spirit.

- **[[Thornwick Fingered Gideon... TO DEATH!!!]] (Session 56):** Present at the final battle according to the original attendance field and established player convention; individual actions unknown.

- **[[The Gay Clicker]] (Session 57):** Assigned to the Material Plane party at the formal split; all characters advance to **level 16**.

- **[[All the Homies love Garth the Guild Guard]] (Session 58):** Travels with the Material Plane party to the Griffin Empire and stops in Bloomsburrow.

- **[[Diamonds are a Girl's Best Friend]] (Session 59):** Participates in the shopping and lore encounters in Crownsburrow.

- **[[All the Homies love Garth the Guild Guard]] (Session 58):** Probably receives Boots of Elvenkind; rolls **100** on a Wild Magic surge, whose effect is concealed and may activate later at the DM’s discretion.

- **[[Diamonds are a Girl's Best Friend]] (Session 59):** Receives a gallon of unrefined beholder fluid; no change to Bloodwell Vial occurs.

- **[[What the hell happened at Tangambalanga]] (Session 60):** Recognized as Lord Quest in Tangambalanga; finds Ernon and Divari alive but magically imprisoned, and tells them he has forgiven Warrick.

- **[[Battle for Weary's Keep]] (Session 61):** Acquires [[Blinky]] and the [[Gold-and-Silver Crown]]. Magically ages **30 years** (approximately 27 to 57) and loses **4 Constitution** during the fight.

- **[[Collin Fucks Me In-Game]] (Session 62):** Petrified by Wild Magic and killed when possessed Jimminey shatters his body. Diane restores him with [[True Resurrection]], reversing the magical aging and Constitution reduction (player confirmation). Their soul-merging condition ends. Reclaims the keep and frees his parents; gives Ernon a sending stone.

- **[[Hit the Ground Running]] (Session 68):** Reunited with his family in recovering [[Tangambalanga]]. His **[[Constitution]] score decreases by 2** (cause unknown to him). Sees infernal markings and Biara’s disguise through [[True Seeing]], then forgets the preceding **24 hours** through a separate wild magic surge (61). Confronts the impostor.

- **[[Omnomicon Question Session]] (Session 68.5):** Consults the [[Omnomicon]] about infernal runes, Alaric, Grand Arbiters, regional threats and the marking glyph; answers represent the book’s knowledge. Exact location and in-world timing unverified.

- **[[Corrupted Castle Calamity]] (Session 69):** Believing he is dreaming, casts Reverse Gravity and blasts open the throne room roof. Good surge 55 duplicates a left shoe; Neutral surge 54 creates a temporary independent duplicate linked by damage and spell slots.

- **[[What Goes Up, Must Come Down]] (Session 70):** Ends concentration; both Wearys share damage and doubled healing and fall unconscious. Antimagic containment distinguishes the duplicate, which burns away; its remaining essence, described as a fraction of the Veil, merges into the original. Effects unknown.

- **[[Telephone with Emily (Missed Session)]] (Session 71):** Accompanies Diane and Isabelle by narrative arrangement; no individual action confirmed.

- **[[Old Friends, New Allies|Old Friends, New Allies]] (Session 79):** Helps extract the Hell Knight brothers. A wild surge permanently swaps his **[[Strength]] and [[Intelligence]] scores**; exact pre/post values unverified. A separate insult surge ends at the next long rest. [[Mordenkainen's Private Sanctum]] disrupts an active scrying effect.

- **[[All's Well That Ends Well]] (Session 80):** Presents [[Sprout]] to [[Stan Callahan-Morgan]] and signs the magical promise as collateral. His protective magic disrupts another scrying sensor.

- **[[Penny in the Air...]] (Session 81):** Creates basket and fabric using **5th- and 7th-level Creation**. A surge gives him gills; Diane and Phoebe reverse the danger. Transforms into a hostile adult green dragon during the fall.

- **[[The Penny Drops]] (Session 82):** Dragon form ends after Qhira and her servants defeat it. Avoids memory loss by rerolling a surge; daylight blindness removed by Diane. Reaches safety using his Astral Shard. Temporary rhyming/singing benefit; its expiration after a long rest is confirmed in Session 85 (A49 TXT 163).

- **[[Daniel's Last Session]] (Session 83):** Receives Thornwick’s recovered axe from Grayson and loans it to Wasabi; temporary underwater breathing surge.
- **[[Anyone and Everyone]] (Session 84):** Permanent Strength/Constitution swap leaves **STR 14, CON 10, max HP 103** at the level-16 checkpoint (32 HP lost). Uses Astral Shard with subtle Prestidigitation; no surge from the cantrip.
- **[[The Scales Tip]] (Session 85):** Crosses the trapped bridge inside Grayson’s Bag of Holding; investigates the shrine cauldron. The temporary rhyming/singing and underwater breathing effects are both confirmed ended after the long rest (A49 TXT 163).

- **[[Mother's Wrath]]** — In S86, Ol’ Betsy assimilates him and uses his magic; Phoebe disperses the shadow and he collapses unconscious (not a death). Receives [[Lunitari's Opal Pendant]] in a private audience. In S88, overloads it, falls 100 feet for 39 damage and suffers a mobile antimagic field and mimicked-speech restriction until a long rest. See the item for storage history. Advances to **level 17** with the Material Plane party.

- **[[Krack a Lackin]] (Session 89):** His mobile antimagic field causes Grayson to collapse and reassemble outside it. Both the field and restricted speech end with the long rest.
- **[[Experimental Gloryholes]] (Session 90):** Discharges the pendant to empower Counterspell and shatter a death crystal; a later surge permanently increases Dexterity by **2**, to **19**. A neutral surge changes his appearance without a known mechanical effect.

- **[[All the Homies love Garth the Guild Guard]] (S58):** Weary and Diane disclose their respective connections to Lunitari and Apollo; the private instructions and audiences are not established as shared party knowledge.

- **[[Campaigns/Sands of Desolation/Session Journal/Lich, Please|Lich, Please]] (Session 91):** Bend Magic and Crown of Stars result in a permanent **+2 Wisdom score**. A neutral surge from an interrupted Globe of Invulnerability is stored as Neutral 13; a later interrupted Synaptic Static triggers a neutral surge that produces gills. The gills grant temporary underwater breathing (owner-relayed clarification after S91); exact duration and expiry not established. Falls to zero HP in the false lich fight and recovers; no death. Afterward investigates elemental energy with **[[Arcana]] 18**.

### Family, soul and patron continuity
- S19: Weary offers assistance with Warrick's pact, and their later reconciliation distinguishes Weary's forgiveness from any reconciliation of Warrick with their parents (not established). Warrick witnessed the earlier ritual; preserve its private knowledge boundaries. S60 discovery of the captured parents, S62 liberation and S68 reunion are separate checkpoints; the Lord Quest estate from John Athen's account is distinct from the family home. Ernon and Divari remain Helpful.
- Havoc consumed part of his soul; S23 Hero's Bane exchange returned the missing fragment. No full terms of Grayson's exchange established. S62 True Resurrection restores Weary, reverses magical aging and Constitution loss and ends soul pairing with Diane. S68 soul scar and renewed Constitution loss are separate; no independently recovered additional resurrection penalty. S70 residual duplicate essence merges into him, consequences unknown.
- S79 permanent Strength/Intelligence swap; S84 permanent Strength/Constitution swap leaves STR 14, CON 10 and costs 32 maximum HP at level 16. S83 temporary underwater breathing ends by S85. S86 unconsciousness is not confirmed death. S88 field and speech restriction expire S89; S90 stored bad surge discharged to empower Counterspell, crystal breaks and pendant empty, +2 Dexterity (19), cosmetic reptilian transformation duration unknown. No unrevealed surge outcome inferred.
- Blinky last confirmed at Weary's Keep; Buster last confirmed at the Infinite Mausoleum, no assumed current presence. Dawn and Dusk left safely at Western Border Gate in S81 and no retrieval confirmed.

## Additional Details

[[Campaigns/Sands of Desolation/Other/Aceso Aid|Aceso Aid]] — Weary and Diane's shared caravan, drawn in and described by the original character notes (p. 9). The player tentatively dates receiving it to after their marriage.


> [!warning]- ✧ Out-of-Character Knowledge
> The pre-campaign history is based on a retrospective player account. Preserve the order in which later-session information becomes known; do not backfill future reveals into Session 1. Do not assume Diane knew about Havoc while Weary was magically prevented from telling her.

> [!note]- Additional character art
> **Diane and Weary**
> ![[z_Assets/Sands of Desolation/Diane and Weary.jpg|360]]

> [!note]- OOC later progression evidence
> See [[Reconstruction/Sands of Desolation/Batch Records/Batch 12 - Reconstruction Record#Source 10|Batch 12 supplemental evidence]] for player-confirmed later multiclass/patron information. Exact timing remains unverified; the historical checkpoint is unchanged.

> [!note]- Soul scar and memory loss (OOC)
> The original Session 68 journal attributes the renewed Constitution loss to the scar on his mortal soul from his petrified body being shattered. Weary does not know the cause. Whether this is the previously undocumented resurrection consequence remains uncertain. The wild magic memory loss is separate; persistence beyond Session 68 is unknown.

### Unique Abilities

**Build (OOC):** Wild Magic Sorcerer 16 / Trickery Cleric 1, total level 17 (S88; owner-confirmed in Stage 3 Pass 8); starting Sorcerer 9. The [[Reconstruction/Sands of Desolation/Sources/DM & Player Clarifications/2026-12-19 Weary - Character Sheet.pdf|December 19 character sheet]] identifies Glasya Tiefling and records five Metamagic options, Eldritch Adept, Metamagic Adept, Infernal Constitution and Fey Touched. See [[Weary - Character Reference]] for class-specific spellcasting and dated sheet values.
- Ordinary surge checks only on leveled spells, not cantrips (S84); Controlled Chaos is available, Sorcery Surges requires Sorcerer 18. Do not look up unrevealed surge results.
- S79 permanent STR/INT swap; S84 permanent STR/CON swap and 32 maximum HP lost at level 16; S90 Dex 19 and reptilian visual transformation (duration unknown). The pendant was empty at S90 close; S91 stores one unrevealed surge and permanently increases Wisdom by 2. The December 19 sheet displays **WIS 16**, confirmed by Mason to already include the S91 +2. Gills appeared in S91 and temporarily grant underwater breathing; exact duration/expiry unknown, distinct from earlier temporary aquatic effects. Historical checkpoints remain dated.

### Inventory

- [[The Wanderer's Guide to the Multiverse/Treasure/Astral Shard|Astral Shard]] — demonstrated movement with Metamagic. [[The Wanderer's Guide to the Multiverse/Treasure/Ring of Spell Storing|Ring of Spell Storing]] listed on the Dec 19 sheet; distinct from [[Campaigns/Sands of Desolation/Other/Ring of Spelling|Ring of Spelling]]; stored spells and acquisition date unknown.

- [[Campaigns/Sands of Desolation/Other/Hexing Bloodwell Vial +2|Hexing Bloodwell Vial +2]] — custom enhancement commissioned in S7; the dated Dec 19 sheet confirms the +2 form, not its completion date.
- [[Campaigns/Sands of Desolation/Other/Weary's Robe of Useful Items|Weary's Robe of Useful Items]] — distinct from Diane’s robe; owner confirmed separate inventories on Dec 19. Patch listing from that dated sheet, not an S90 count.

- **Boots of Elvenkind** (probable, S58).
- **One gallon** of unrefined beholder fluid (S59); see [[Campaigns/Sands of Desolation/Other/Beholder Piss|Beholder Piss]].

- [[Campaigns/Sands of Desolation/Other/Gold-and-Silver Crown|Gold-and-Silver Crown]] — recovered Session 61; retains necrotic magic in Session 62.
- Sending stone — one given to [[Ernon Quest]] in Session 62.

> [!note]- Residual duplicate essence (Session 70)
> A34 02:47–02:56: a fraction of the Veil / residual essence of the temporary duplicate merges into Weary. Wiley explicitly leaves the consequences unknown. Track as a continuing unresolved condition, separate from previous soul scar, Constitution loss and memory loss. No separate People note.

**Session 79 inventory:** Potion of Polychromide consumed (divided between the two brothers by DM adjudication). Permanent Strength/Intelligence swap; numerical values pending original sheet verification.

**Lasting surge (S84):** Strength 10 → 14; Constitution 14 → 10. **32 maximum HP lost** at level 16. Confirmed permanent; distinct from earlier soul-scar losses and the temporary S83 underwater breathing. *Source: A47 and Mason’s clarification; [[Batch 25 - Reconstruction Record]].*

- [[Campaigns/Sands of Desolation/Other/Lunitari's Opal Pendant|Lunitari's Opal Pendant]] — obtained S86; stored Bad 8 discharged as raw energy in S90, leaving it empty at that checkpoint. In S91 it stores **Neutral 13 (1/3)**; effect unrevealed. S88 speech restriction and mobile antimagic field ended at the S89 long rest. The earlier Delayed Blast Fireball was probably suppressed by the field. No unrevealed outcome consulted.
- **Permanent surge (S90): +2 Dexterity (19, +4 modifier).** Reptilian appearance has no observed mechanical effect.

> [!warning]- Private Lunitari continuity (OOC / individual knowledge)
> S6 private encounter, S32 second chance, S43 warning during discussion of Joseph and S58 public disclosure are separate knowledge checkpoints. S86 she calls him her champion, asks him to bring order to chaos, show greater devotion, resume Religion checks after long rests, use Wild Magic, make her proud and stop dying. No further specific mission, automatic Chosen classification, divine intervention rules or moral alignment inferred. Do not backdate public knowledge to private scenes. The concealed life-support apparatus seen beneath Graves's illusion during temporary Truesight is also restricted to Weary and any later demonstrated recipients.

**S91 lasting surge:** **+2 Wisdom score**, permanent; December 19 sheet displays **WIS 16**, already including the +2 (Mason confirms; do not add it again). Gills developed, temporarily granting underwater breathing; exact expiry not established. Reptilian appearance from S90 had no observed mechanical effect and no verified reversal. *Source: [[Reconstruction/Sands of Desolation/Live Session Records/Session 91 - Reconstruction Record|Session 91 reconstruction record]].*

> [!warning]- S91 coin clarification (OOC)
> Wiley distinguishes the five current mysterious coins from the Fox’s coins removed in S52. Possible similarity to Phoebe’s other coins is tentative; not established as her soul gems. See [[Campaigns/Sands of Desolation/Other/The Fox's Cursed Coins|The Fox’s Cursed Coins]]. *Source: [[Reconstruction/Sands of Desolation/Live Session Records/Session 91 - Reconstruction Record|Session 91 reconstruction record]].*

> [!note]- December 27 supplemental condition check
> Mason relays that the S91 gills are temporary and allow breathing underwater; he expects them to expire by the next session, but that is a prediction. Reptilian appearance remains of undetermined duration, suspected temporary. No reversal yet established and no unrevealed Neutral 13 effect consulted. Source: [[Reconstruction/Sands of Desolation/Sources/DM & Player Clarifications/2026-12-27 - Post-Review Owner Relay|December 27 owner-relayed clarifications]].
