---
type: Creature
subtype: PC
date: 03-29-2026
campaign: Sands of Desolation
world: Astodan
summary: Exiled fairy king seeking his son; he attributes his ruined kingdom and skull curse to Baba Eris Whitewood.
status: Active
aliases:
- Thornwick Nightshade
tags: []
attitude: Helpful
alignment: null
statusAsOf: '[[Quicky Licky Thornwicky]]'
player: Dalton
race: '[[Fairy]]'
class: '[[Fighter]]'
subclass: null
level: 17
startingLevel: 9
home: '[[Feywild]]'
location: '[[Shadowfell (Astodan)]]'
affiliations:
- organization: '[[Worlds/Astodan/Organizations/Fey Fairy Alliance|Fey Fairy Alliance]]'
  role: Former king
  status: Former
  certainty: Thornwick testimony and preexisting kingdom record; formal name unverified
relations:
- person: '[[Baba Eris Whitewood]]'
  type: Enemy; Thornwick attributes his exile and skull curse to her
  certainty: Confirmed
- person: '[[Gork]]'
  type: Has sidekick
  certainty: Confirmed (December 4–5 clarification)
- person: '[[Worlds/Astodan/People/Johnwick Nightshade|Johnwick Nightshade]]'
  type: Son
  certainty: Confirmed; name verified by retrospective DM clarification
- person: '[[Worlds/Astodan/People/Thornwick''s Genie Patron|Thornwick''s Genie Patron]]'
  type: Efreeti pact patron
  certainty: Thornwick testimony S64–65; S72 manifestation
- person: '[[Worlds/Astodan/People/The Fox|The Fox]]'
  type: Personal enemy; inflicted soul-linked wing injury
  certainty: S72/75 direct hostility; other connections uncertain
- person: '[[Campaigns/Sands of Desolation/The Party/Ozzy|Ozzy]]'
  type: Companion and rescuer
  certainty: S43 rescue and S64 gratitude/leverage disclosure
- person: '[[Campaigns/Sands of Desolation/Other/Damien Castellanos|Damien Castellanos]]'
  type: Companion and rescuer; committed to help find Johnwick
  certainty: S43 rescue and S66 commitment
- person: '[[Worlds/Astodan/People/Thrax|Thrax]]'
  type: Adversarial contact who discussed his axe and missing son
  certainty: S38; claim of knowledge not independently verified
image: '[[z_Assets/Sands of Desolation/Thornwick.jpg]]'
party: Shadowfell
---
# Thornwick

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

Thornwick Nightshade is a **fairy and exiled king** whose face bears a **skull fused to it by a curse**. His family's signet ring is a personal reminder of his lost kingdom and son. His original cursed legendary [[Axe of the Dwarven Lords]] was displaced by a Deck of Many Things draw; he later received [[Fairy Avenger|Thorn's Wick]], the Fairy Avenger, through an efreeti's wish. The original axe was recovered by the Material Plane group in Session 83 and transformed in Session 84; Thornwick has not regained it. The replacement’s complete properties remain unknown. He wears a ring around his neck associated with an open-ended efreeti pact; the terms and the source of his dark aura remain unresolved.

## Background & History

Thornwick says [[Baba Eris Whitewood]] ruined his kingdom, exiled him from the Fey realm, and attached the skull to his face. Her defeat did not resolve his curse. Recovering his signet ring restored memories of his family, including a missing son. [[Diane]] once scryed on his son in an unidentified castle near a winged undead being. Baba Eris claimed to raise Johnwick against his father; later deceptive or uncertain sightings and sensed presences have not reunited them. No present condition or precise captor established. During the planar merger he sensed a tether to his son deep in the Shadowfell and subsequently believes he senses him chained within a keep in the distant city. This identification is not independently verified. He was rescued from [[The Pit]] by [[Ozzy]] and [[Damien Castellanos]]; his assistant [[Gork]]'s soul was later exchanged for Ozzy's return.

> [!warning]- Supplemental recollection (OOC)
> Dalton tentatively recalls [[Thrax]] saying the son would not be in the City of Brass and might already be dead. His recollection is explicitly hazy; neither location nor death is established. See [[Where Is Thornwick's Son]] and [[2026-12-11 Batch 21 Dalton Supplemental Clarifications]].

## Personality & Motivations

**Finding and protecting his son** is Thornwick's clearest ongoing goal. He is direct, physically forceful and willing to take substantial risks. He grieved the loss of Gork and expressed an obligation to Ozzy for his rescue. He seeks additional power to confront the Fox and Skeletor and rescue his son, including accepting an open-ended pact with an efreeti whose price is unknown. No concrete plan to reclaim his throne or restore his kingdom has been established.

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



- **[[Battle for the Bulge]] (Session 5) — Gideon's hemisphere:** In the final stretch of the battle with [[Gideon]], Thornwick succeeded on a **Strength check** and physically tore the mysterious [[The Hemisphere of Gideon|hemisphere]] out of Gideon's chest. This is confirmed by the player's retrospective recollection and the historical journal; the battle's final moments were not recorded.
- **[[A Second Session has Hit the Towers]] (Session 6) — Fox token and Arthur's confidence:** During a watch at the cave, Thornwick noticed an imprint resembling the iron token previously brought by [[The Fox]]. He found the shape familiar from his past, but could not place it; it stirred a feeling of **sorrow**. In a separate private conversation, [[Arthur Morgan|Arthur]] told Thornwick that his outward appearance was a disguise adopted in response to prejudice and mistreatment. Arthur's actual appearance was not disclosed in the recording. Neither confidence was established as general party knowledge.

> [!warning]- ✧ Reconstruction provenance (OOC)
> The token's connection to Thornwick's past has **not** been explained. Do not infer an established alliance or enmity between Thornwick and the Fox. The Gideon check is player-corroborated but missing from audio. Evidence: Session 5 written account, B10 and the approved journals.

- **[[Cave Divers be Like]] (Session 7) — Thornwick's account of Baba Eris:** He told companions that [[Baba Eris Whitewood]], a hag from the Fey realm, destroyed his kingdom, exiled him to the Material Plane, and fused a skull to his face. He woke from a troubling vision of a hag and warned that "she is coming." These are Thornwick's reported experiences and accusations; the hag was not physically encountered during this session.
- **[[Cave Divers be Like]] (Session 7) — Matching symbol:** When [[Drax]] and [[Thrax]] displayed the banner carried by duergar raiders, Thornwick recognized the emblem as matching the mark on his flesh. The connection suggests [[Baba Eris Whitewood|Baba Eris]] may be involved, but it does **not** establish who commands the raids. See [[Who Is Behind the Duergar Raids|Who Is Behind the Duergar Raids?]].
- **[[Falatir's Sacrifice]] (Session 9) — Confrontation with Falatir:** Thornwick and [[Falatir]] came close to fighting as suspicions about a concealed coin escalated. A wedding ring was forcibly removed, but the record does not establish whether Falatir's finger was severed. Falatir later departed after his apparent sacrifice.

> [!warning]- ✧ Batch 3 reconstruction provenance (OOC)
> Thornwick's account identifies Baba Eris as his persecutor, and the duergar banner bears a matching emblem, but the raiders' employer and the mechanics of the curse remain unconfirmed. The hag-associated token discussed in Session 7 is not proven identical to the Fox's iron token or Falatir's later concealed coin.

- **[[Falatir's Sacrifice]] (Session 9):** The subsequent session's opening recap places Thornwick's discovery that he had a **son** and acquisition of an extraordinary axe before Session 10. The precise earlier encounter remains unverified; Dalton subsequently identifies the original weapon as the [[Axe of the Dwarven Lords]] ([[2026-12-11 Batch 21 Dalton Supplemental Clarifications]]).
- **[[Isabelle 2, Electric Boogaloo]] (Session 10):** Confronted [[Baba Eris Whitewood]] inside a cavern in the [[Grey Mountains]]. The party defeated the hag and a monstrous giant identified for Bestiary purposes as a [[Mouth of Grolantor]].
- **[[Amorphous Dreams]] (Session 11):** Recovered his family signet ring from the cavern aftermath; it triggered powerful memories of his kingdom and son. A dark figure in a dream appeared consistent with [[The Fox|the Fox]], but its identity was not named to Thornwick. The guild altered his axe to hover at his side.
- **Personal mystery:** [[Where Is Thornwick's Son|Where is Thornwick's missing son?]] This remains unresolved by the end of Session 12.
- **[[We Meet the Fox]] (Session 12):** Learned the axe has a curse affecting non-dwarf wielders and changing their stature. [[Diane]] used *[[Greater Restoration]]* to undo the immediate physical transformation. His **separate fused skull-mask curse remained**. A dark visitor taunted him about his kingdom and son and induced him to agree to play an unclear game; no precise binding terms were established. The visitor's identity as [[The Fox|the Fox]] is confirmed only out of character.

- **[[We find Thornwick's Son]] (Session 13):** [[Diane]] successfully scryed upon Thornwick's missing son, [[Johnwick Nightshade]], showing him alive in an unknown castle near a winged intelligent undead figure. The figure noticed and destroyed the scrying sensor. Thornwick was relieved yet uneasy. [[The Fox]]'s connection to Thornwick's mask and [[Grayson]]'s coin remains a lead, not proof that the two objects are identical.
- **[[The Session of Surge]] (Session 15):** While in [[New Phyrexia]], Wild Magic briefly made Thornwick miniature and imposed an ally-contact condition. These were temporary effects; their exact carryover should not be assumed.

- **[[Travel & Lore for Weary]] (Session 19):** Received counsel from [[Narci]] about his missing son, responsibility, and what kind of father he would be.
- **[[Into the Fiery Butthole]] (Session 20):** Enlarged himself and tried to block [[Arthur Morgan|Arthur]]'s advance during the struggle over the sword.
- **[[A Mound of Flesh]] (Session 21):** Fought the living mound and attempted to prevent [[Arthur Morgan|Arthur]]'s attacks on companions.

- **[[Away to the Caldera!]]:** Accompanied the party toward [[Cinderfang]] and the [[Luciferian Caldera|Caldera]]. During the handling of the [[The Hemisphere of Gideon|hemisphere]] at the fiendish gate, another companion's stumble nearly pulled him onto its dangerous exposed side.
- **[[Free of the Sword]]:** Joined the group investigating the lightning-wreathed obelisk and was later reported flying around the [[Luciferian Caldera|Caldera]] while enormously enlarged. The spell or ability involved is not firmly established.
- **[[A Soul of Light]]:** Rejoined the others at the crater rim and continued toward the descent into the [[Luciferian Caldera|Caldera]].

- **[[To the Infinidungeon!]] (Session 28):** Temporarily steps away from the main company on a sidequest while the others enter the [[Infinite Mausoleum]]. Dalton plays [[Jingles]] during the separation. See [[Reconstruction/Sands of Desolation/Batch Records/Batch 12 - Reconstruction Record#Source 11|Wastes expedition]] for the separately played search for his son through the Wastes. Status: **Away**.

- **[[Death of a Wanderer]] (Session 36):** In a separate scene, [[Evil Noisy Owlbear|Evil Owlbear]] attempts unsuccessfully to turn Thornwick and [[Arthur Morgan|Arthur]] against the party. Main party did not witness this; Thornwick remains Away.

- **[[Duality of Mason]] (Session 37):** Returns to the party with [[Arthur Morgan|Arthur]]; [[Gork]] is identified as his assistant.

- **[[Burn that shit]] (Session 38):** [[Thrax]] temporarily takes his axe, claims to know where his son is and who holds him. The axe returns by an unclear mechanism.

- **[[Highlander Rules]] (Session 40):** Apparently attacks the Greymonts during the ball, goes down and is captured after the party escapes.

- **[[We Invent Consent]] (Session 42):** Capture reported in the notes; Wiley places it at the ball. The later Session 43 journal establishes the rescue date; Missing status applies through Session 42 only.

- **[[We Forget Consent]] (Session 43):** Freed from captivity by [[Ozzy]] and [[Damien Castellanos]] using two Wish spells. His leg restraint was eventually removed. A wild magic surge exchanges Intelligence and Wisdom; duration is unknown.

- **[[The Meetings Keep Dragon On]] (Session 45):** Expresses obligation to Ozzy for the rescue and helps distribute revised pamphlets at the summit.

- **Batch 13 clarification:** Wiley identifies the facility from which Thornwick was rescued in Session 43 as [[The Pit]]; geographical location unknown.

- **[[Zach Dies Again]] (Session 47):** Grieves the exchange of [[Gork]]’s soul for [[Ozzy]]’s return, damages the cart, then redirects his anger toward a building after persuasion. A deck draw (likely Talons) destroys magical possessions including his Bag of Holding; his [[Axe of the Dwarven Lords]] vanishes to an unknown location rather than being destroyed (Wiley confirms the displaced item was the axe; Dalton confirms its name). His [[Belt of Giant Strength]] remains because of a prior Wish preventing removal.

- **[[When you mess with the Bean]] (Session 48):** Attendance tentatively recalled; no specific combat action recovered.

- **[[The Whole Burrito]] (Session 49):** Sharpens an axe at [[Renline]]; its relationship to the displaced artifact is unknown.

- **[[Code Names for Gay Sex]] (Session 50):** Charms the Efreeti with his Stone Rune. Three wishes change his son’s heart, transport the party and cart outside Renline, and secure a promised item against the darkness. The request to restore Arthur fails; the reddish note and promised weapon remain unresolved. See [[Reunite Thornwick with His Son]] and [[Where Is Thornwick's Son]]. Player recalls likely absence in Sessions 51–52; location after Renline unconfirmed.

- **[[Let us Battle!]] (Session 53):** Receives [[Fairy Avenger|Thorn's Wick]] (the Fairy Avenger) from the Efreeti’s final wish and destroys a siege tower.

- **[[The Battle Rages On]] (Session 54):** Participates in the east-gate initiative.

- **[[Thornwick Fingered Gideon... TO DEATH!!!]] (Session 56):** Kills [[Gideon]], by an undocumented method.

- **[[The Gay Clicker]] (Session 57):** Assigned to the Shadowfell party at the formal split; all characters advance to **level 16**.

- **[[The Gay Clicker]] (Session 57):** Senses a tether to his son deep within the Shadowfell; exact location and condition unknown.

- **[[The Shadows Loom]] (Session 64):** Senses a presence he associates with his son in the city’s keep. Discusses efreeti pact and ring; dark aura detected at the peak.

- **[[Castlevania]] (Session 65):** Describes an open-ended pact with an efreeti for power to rescue his son, no specific price known. Keeps a [[Full Soul Gem]] in his Bag of Holding.

- **[[Rest in Embers]] (Session 67):** Loses speech for **3 long rests** after a History check and subsequent roll; Char has not seen his son. Receives [[Spiked Chain]] and **3 [[Light Bomb|Light Bombs]]**, carried in his Bag of Holding; warned of danger from active Fox-related curses.

- **[[Here comes Trouble, and make it Double]] (Session 72):** Loses use of both wings through the Fox’s soul-linked injury. His [[Worlds/Astodan/People/Thornwick's Genie Patron|genie patron]] estimates two to three days before offering repair; Thornwick accepts a **one-week** challenge without relying on the genie to repair his wings, for a potential stronger boon.
- **[[Back from the Break!]] (Session 75):** Helps Damien activate paired Light Bombs. One wing regains function when the spire falls; flight remains impaired. No known change to the genie challenge. The Fox claims his son lacks a mouth and legs and has changed since the Wish; these claims remain unverified.

- **[[Quicky Licky Thornwicky]] (Session 78):** Shadowfell party advancement to **Level 17** is confirmed in the opening recap (exact award timing unverified). Receives the Quicky Licky blessing and shared telepathic link.

### Wastes expedition and rescue continuity
The separate, undated Wastes expedition with Damien after S28 and before S37 explored floating islands and encountered an apparent son in a cave who decayed and called him a failed father. This is not a confirmed sighting of Johnwick. A previously granted Wild Magic Wish causes clothing to reappear, repair or reassert itself whenever removed/destroyed. Evil Noisy Owlbear's private attempt to turn the pair against Diane and Weary failed; Gork was recruited as a guide, details disputed. See [[Reconstruction/Sands of Desolation/Batch Records/Batch 12 - Reconstruction Record#Source 11|Wastes expedition]].
- S40 capture at the Greymont ball, Missing through S42, escaped S43 after Ozzy and Damien infiltrated The Pit. First Wish transports Thornwick, Damien and possessions to the party; second transports Ozzy. Sylas observed in Oni form by the infiltrators, no race/class or laboratory geography inferred. Ozzy later says leverage motivated her use of a Wish; Thornwick expresses gratitude.
- S47 loss of Gork evokes grief and anger. Gork's soul exchanged for Ozzy's return; no consent, destruction or permanent impossibility of recovery established. Gork's body last seen by Material Plane party S68; Thornwick's awareness of that is not established.
- S50 three Wishes: reported change of Johnwick's heart, safe transport outside Renline, weapon promised and received S53. Efreeti unable to restore Arthur. S64 Thornwick explains he wants his son to be well, even if he cannot forgive or reunite; unknown pact price/aura. S72 Fox severs wing connections; Damien assists in relearning walking. Patron offers aid after 2–3 days or possible stronger boon after one week without flight or relying on genie repair. S75 one wing restored at spire's destruction, S78 flies with impairment; no established fulfillment, breach or boon.
- S75 Fox claims Johnwick wants to see his father and lacks mouth and legs, unverified; Thornwick vows to erase the Fox. S78 risks his life to activate paired bombs, asks others to save his son if he dies. Northern spire satisfies condition for secret entrance; route not yet disclosed. [[Reunite Thornwick with His Son]] remains active.

> [!warning]- December 29 — Wastes pool and confinement (restricted)
> Emily recalls Strength depletion and spontaneous Wish restoring clothing/equipment during floating-island chapel pool entry, Fox encounter, apparent son and Nightwalker pursuit. Exact object, death state, numbers and mechanisms uncertain. Preserve prior clothing effect, no new death or quest resolution. S43 rescue recollection adds slab restraint and threat. See [[Campaigns/Sands of Desolation/Mysteries/Where Is Thornwick's Son|Where Is Thornwick's Son]], [[Campaigns/Sands of Desolation/Player Knowledge & Theories/The Fox and Black Ichor Theory|The Fox and Black Ichor Theory]], [[Worlds/Astodan/Places/The Pit|The Pit]].
>
> Source: [[Reconstruction/Sands of Desolation/Production Supplemental Updates/2026-12-29 - Lore and Theory Evidence Supplement|December 29 evidence supplement]].

## Additional Details


**Level history (OOC):** Starting level 9; level 13 at the Session 37 checkpoint; working level 14 in Batch 14 (exact award unverified); level 16 at the Session 57 split. See the progression ledger for chronology.

### Unique Abilities

**Build (OOC):** Level 17 Fairy Fighter; S78 recap confirms level. The undated Dalton attack reference (see source and artwork below) supports Fighter — Rune Knight (Giant's Might, Fire Rune), Rogue — Swashbuckler (Fancy Footwork, Sneak Attack), Barbarian (Rage, Reckless Attack; subclass unknown), and Warlock — The Genie (Genie's Wrath). These are feature-based components; exact level split and feat selection/progression remain unverified. Attack sheet also lists Sharpshooter and Great Weapon Master, Action Surge (one per short rest), thrown Sneak Attack (3d6), Fire Rune (2d6 fire), Trip Attack (1d6, DC 18 STR save or prone for large or smaller), Genie's Wrath (5 fire once per turn), and Hex (concentration, 1d6 necrotic); treat these as undated source entries, not universal or present weapon values. Combined attack calculations are not intrinsic properties of Thorn's Wick; do not apply Waffles's custom stacking rule to Thornwick. Impaired flight and S43 ability-score swap remain qualified; temporary S78 Haste and thought link are not permanent.

- **Inability to Undress:** A lasting magical effect from a Wish accidentally granted by Weary’s Wild Magic surge. Clothing reappears, repairs or reasserts itself if he tries to remove or destroy it. See [[Reconstruction/Sands of Desolation/Batch Records/Batch 12 - Reconstruction Record#Source 11|Wastes expedition]].

### Inventory

- [[Campaigns/Sands of Desolation/Other/Fairy Avenger|Thorn's Wick]] (Fairy Avenger), received Session 53; original [[Campaigns/Sands of Desolation/Other/Axe of the Dwarven Lords|Axe of the Dwarven Lords]] lost Session 47.

- [[Campaigns/Sands of Desolation/Other/Spiked Chain|Spiked Chain]] (S67); three [[Campaigns/Sands of Desolation/Other/Light Bomb|Light Bombs]] originally assigned to Thornwick and three to Damien. Four total expended across two spires; **two remain in party custody**, exact current custodian unconfirmed.

> [!note]- Additional character art
> **Thornwick on his axe**
> ![[z_Assets/Sands of Desolation/Thornwick on his Axe.jpg|360]]

> [!note]- Additional battle artwork and combat reference (OOC)
> **Thornwick and Soren during the Gideon and Sovereign fight** — Dalton's sketch; Mason tentatively identifies the opposing figure as the Sovereign. Exact scene/session unverified.
> ![[z_Assets/Sands of Desolation/Thornwick and Soren - Gideon and Sovereign Battle - Dalton Sketch.png|360]]
>
> **Thornwick's attack sheet** — undated player reference; not a complete character sheet or a dated rules adjudication.
> ![[z_Assets/Sands of Desolation/Thornwick - Attack Sheet - Dalton.png|360]]
> See [[2026-12-11 Batch 21 Dalton Supplemental Clarifications]] for a transcription summary and build evidence. Do not assign exact multiclass levels or backdate the listed features from this sheet alone.

**Original axe update (S83–84, other party):** [[Campaigns/Sands of Desolation/Other/Axe of the Dwarven Lords|Axe of the Dwarven Lords]] recovered by Grayson, handed to Weary for eventual return, loaned to Wasabi and subsequently transformed. Grayson has custody; Thornwick’s knowledge of these developments is unestablished. Thorn’s Wick remains his distinct replacement weapon.

> [!warning]- Stage 2 — restricted supplemental evidence
> Dalton’s feature/attack reference and historical clarifications support Fighter (Rune Knight), Rogue (Swashbuckler), Barbarian (subclass unknown), and Warlock (The Genie) components. Exact level split, complete current build and the weapon’s intrinsic properties cannot be established from the feature sheet alone. Preserve confirmed Fighter metadata; do not assign unsupported numerical levels or extra class/subclass values.

> [!note]- Historical character metadata (OOC)
> Earlier alignment field: **Chaotic Good**. Unverified legacy classification, not a current confirmed alignment.

> [!warning]- Private historical knowledge
> S6 Fox token evokes sorrow; its relation to Thornwick’s past remains unresolved. Arthur privately confides his disguise; no disclosure to the wider party established. S11–13 dark visitor taunts him, he accepts an unclear game, privately senses a presence associated with his skull mask and Grayson’s coin. Possible knowledge of the Fox’s name is not confirmed party-wide. No proof of identical tokens, a single curse, or that the Fox was responsible for the Wastes false-son encounter.

**Last established inventory and conditions:** family signet ring (historical recovery), [[Campaigns/Sands of Desolation/Other/Thornwick's Pact Ring|pact ring]] worn at neck (interior lounge observed S67), Belt of Giant Strength protected by an earlier Wish; Dalton’s December 16 clarification confirms Thornwick received the Stone Giant Strength belt recovered in S89, not Veldrin (relationship to prior protected belt unverified), Full Soul Gem with **50 souls** stored in Bag of Holding S65, Spiked Chain and Thorn's Wick. The original legendary Axe of the Dwarven Lords was displaced, recovered by Grayson and transformed; not returned. Thorn's Wick hovers, but shared mechanics of the axes or replacement rarity are unconfirmed. Skull curse, clothing Wish and impaired flight remain; S43 Int/Wis swap duration unknown. Temporary S78 Haste / four-person thought link are not lasting abilities.

**S89 belt custody clarification (owner-relayed December 16):** Dalton identifies Thornwick as recipient of the [[Belt of Giant Strength|Belt of Stone Giant Strength]], not Veldrin. Preserve the earlier Wish-protected belt history; no assumption that the two accounts identify the same item or both are simultaneously equipped. Source: [[Reconstruction/Sands of Desolation/Grand Campaign Review/Supplemental and Deferred Evidence Disposition Register|owner-relayed Dalton clarification, December 16, 2026 (DAL-01–04)]].
