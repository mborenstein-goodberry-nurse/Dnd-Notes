---
type: Creature
subtype: PC
date: 04-20-2026
campaign: Sands of Desolation
world: Astodan
summary: Returning human warlock in a skeletal body sustained by a personal life-force orb; formerly served Xerac and entered direct service to Hostility in S91.
status: Active
aliases:
- Grayson Underwood
- Underwood
- Bartemous Barry Bardington
- Triple B
- BBB
tags: []
attitude: Friendly
alignment: null
statusAsOf: '[[Lich, Please]]'
player: Zach
race: '[[Human]]'
class: '[[Warlock]]'
subclass: null
level: 17
startingLevel: 9
home: null
location: '[[Hallowed Bastion]]'
affiliations: []
relations:
- person: '[[Xerac]]'
  type: Former patron and master; reportedly severed ties and is pursued by him
  certainty: Historical pact confirmed; current separation and pursuit self-reported
- person: '[[Worlds/Astodan/People/Havoc|Havoc]]'
  type: Counterparty in sword exchange; terms undisclosed
  certainty: S23 witnessed, return S82
- person: '[[Worlds/Astodan/People/Graves Hellborne|Graves Hellborne]]'
  type: Historical business contact and reported dice opponent
  certainty: S15 private business; S16 written accounts; Wiley clarifies soul regained from lich, precise wager unresolved
- person: '[[Worlds/Astodan/People/Hostility|Hostility]]'
  type: Direct service since the false lich’s defeat; not a Chosen appointment
  certainty: Confirmed in Session 91; exact class/patron mechanics unverified
image: '[[z_Assets/Sands of Desolation/Grayson.jpg]]'
party: Material Plane
---
# Grayson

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

**Level history (OOC):** Starting level 9 (Session 4); historical level 13 at the earlier reconstruction checkpoint, based on shared party progression. Present in Session 21; disappeared by Session 23.

Grayson Underwood entered the story as a **human warlock** carrying a staff and a deck of cards, with a small imp described near him. His original appearance should not be confused with his **later skeletal body**, documented by the Caldera expedition; the transformation's exact cause and timing remain incompletely reconstructed. His historical patron was [[Worlds/Astodan/People/Xerac|Xerac]], whose service Grayson says he has left. His metallic skeleton reforms around a personal life-force orb; he says he needs to consume magical beings to sustain himself. His original race remains Human (owner-confirmed); current Warlock class is supported by S87 table discussion. Current subclass, other class levels and the exact mechanical patron change remain unverified. Direct service to [[Worlds/Astodan/People/Hostility|Hostility]] is confirmed in S91, not a formal Chosen appointment.

His skeletal body collapses within Weary’s temporary antimagic field and reforms when removed; extradimensional storage ejects its contents. The limits of this vulnerability remain unknown.

## Background & History

Grayson met the company after [[Worlds/Astodan/People/Xerac|Xerac]] released him and other captives from the [[Worlds/Astodan/Places/Hallowed Bastion|Hallowed Bastion]]. By [[Campaigns/Sands of Desolation/Session Journal/Falatir's Sacrifice|Session 9]], Xerac was identified as his warlock patron. Grayson subsequently traveled apart with Creed and departed the Pirate King’s court. Written S16 sources describe a dice wager against Graves Hellborne for freedom; Wiley clarifies that he won his soul back from the lich. Preserve both without conflating opponents or asserting exact terms. Creed’s death is reported; precise identity, circumstances and association with the imp remain unknown.

After returning in Session 82, he reports running a casino in [[Dwarven Forge]] and separating from Xerac. He describes Skeletor as his former master’s master. His account is testimony, not independent verification of the hierarchy.

## Personality & Motivations

Grayson repeatedly takes **high-stakes gambles and experiments with questionable magical objects**. He purchased an alleged Deck of Many Things from [[Worlds/Astodan/People/Zorth|Zorth]] despite its untested provenance; the deck proved fake. His habit of swallowing or incorporating unusual objects includes a swallowed ring probably Isabelle's Ring of Mind Shielding and an unidentified coin embedded in his skeletal body during [[Campaigns/Sands of Desolation/Session Journal/A Mound of Flesh|Session 21]]. Winning his freedom was a demonstrated immediate aim, but his broader loyalties, the purpose of his dealings with Xerac, and the meaning of his coins remain unresolved. His risk-taking is observable; do not assume a particular hidden agenda from it.

By [[Campaigns/Sands of Desolation/Session Journal/Free of the Sword|Free of the Sword]] (Session 23), Grayson took [[Campaigns/Sands of Desolation/Other/Havoc's Sword|Hero's Bane]] during a witnessed exchange, then vanished into black smoke as [[Worlds/Astodan/People/Havoc|Havoc]] appeared. The companions subsequently spoke of Grayson as dead. **Historical status: Presumed Dead as of Session 23**, since the disappearance and presumed loss were witnessed but his final fate was not established.

In the confrontation with [[Wasabi Meowgi]], Grayson swears by his orb that he seeks freedom rather than power. His consumption of the fallen undead and later attempted consumption of holy souls demonstrate tension between his survival and his companions’ moral boundaries. He alters Wasabi’s memory to redirect his anger toward Xerac.

Describes Xerac as comparatively fair to undead servants (Grayson’s perspective, not independent confirmation).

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

- **Session 4:** Joins the group after Xerac releases the captives. Human warlock with cards and a staff.
- **Sessions 5–6:** Travels with the group through the Towers of Icarus and into Dwarven Forge territory; exact Gideon battle participation is not fully reconstructed.
- **[[Campaigns/Sands of Desolation/Session Journal/Falatir's Sacrifice|Session 9]]:** Grayson is listed with the party, and the original journal identifies [[Worlds/Astodan/People/Xerac|Xerac]] as his warlock patron. The original spelling "Zarach" was corrected by the player. The disclosure's circumstances and any pact terms are not recorded; Xerac did **not** appear in person in Session 9.

- **[[Campaigns/Sands of Desolation/Session Journal/Blueberry Weary|Session 14]]:** Separated from the traveling party, taking **Creed** with him; the original journal and later recap link his errand to [[Worlds/Astodan/People/Xerac|Xerac]] (jokingly called "Lich Diddy" at the table). The precise purpose of the meeting is unknown.
- **[[Campaigns/Sands of Desolation/Session Journal/The Session of Surge|Session 15]]:** Seen speaking privately with [[Worlds/Astodan/People/Graves Hellborne|Graves Hellborne]] at the Pirate King's court. He then left by magical travel with Creed. **Party status: Departed as of Session 15.** This describes the historical checkpoint, not an assertion that he will never return.

- **[[Campaigns/Sands of Desolation/Session Journal/A Deal Broken|A Deal Broken]] — Freedom and return:** Written sources say Grayson won a dice contest against [[Worlds/Astodan/People/Graves Hellborne]], thereby **winning his freedom**. Wiley subsequently clarified that Grayson **won his soul back from the lich**, not just freedom; the exact wager terms remain unknown. The terms, exact location, and sequence of the contest remain unclear. He was back with the traveling company by approximately this period; the user confirms a likely return by Session 16. **Party status changes from Departed (Session 15) to Active.** The same accounts report that **Creed died**, without preserving the precise circumstances. A note about a swallowed wedding ring *probably* concerns Grayson eating Isabelle’s Ring of Mind Shielding, consistent with his practice of consuming magical objects, but the item identification is uncertain.
- **[[Campaigns/Sands of Desolation/Session Journal/Session of Nat 20s|Session of Nat 20s]]:** Present among the companions exploring Foo Fighter territory and the aftermath of the Outskirts settlement attack. The natural-20s / mistaken-messiah episode was largely a running joke; the person responsible is unverified (possibly Grayson or Jonks).

- **[[Campaigns/Sands of Desolation/Session Journal/Travel & Lore for Weary|Travel & Lore for Weary]] (Session 19):** Bought a purported Deck of Many Things and unidentified enchanted hand axe from [[Worlds/Astodan/People/Zorth|Zorth]] for **75 gp total**; authenticity was unverified at the time.
- **[[Campaigns/Sands of Desolation/Session Journal/Into the Fiery Butthole|Into the Fiery Butthole]] (Session 20):** Drew from the purchased deck and learned it was **nonmagical and fake**. Entered the Caldera, moved toward the living mound, was grappled, and used **Potion Mix #5**; specific modifiers and duration remain uncertain. DM Wiley later recalled the mix had not yet been used, conflicting with Zach's contemporaneous use note; its effects are unverified.
- **[[Campaigns/Sands of Desolation/Session Journal/A Mound of Flesh|A Mound of Flesh]] (Session 21):** Was swallowed by the mound, went down, and used *[[The Wanderer's Guide to the Multiverse/Spells/Hellish Rebuke|Hellish Rebuke]]*. Later embedded another unidentified coin into his skeletal body; its source, exact placement and effects are unknown and must not be conflated with Jonks's Fox coin.

- **[[Campaigns/Sands of Desolation/Session Journal/Away to the Caldera!|Away to the Caldera!]]:** Present during the trek toward the Caldera and the discovery of Cinderfang.
- **[[Campaigns/Sands of Desolation/Session Journal/Free of the Sword|Free of the Sword]]:** Took [[Campaigns/Sands of Desolation/Other/Havoc's Sword|Hero's Bane]] during an exchange witnessed by the party, then **vanished into black smoke** as [[Worlds/Astodan/People/Havoc|Havoc]] manifested. [[Campaigns/Sands of Desolation/The Party/Weary|Weary]] regained his missing soul fragment. The party soon spoke of Grayson as dead, but the surviving evidence does not establish his fate. **Party status: Presumed Dead as of Session 23**, not confirmed permanently dead.

- **[[All's Well That Ends Well]] (Session 80):** Appears in the cart as Bartemous Barry Bardington (Triple B), a turquoise-skinned humanoid in a yellow scout uniform. Claims to be a Wizard and joins the expedition. His identity is not yet known to the party.

- **[[Penny in the Air...]] (Session 81):** Claims to be a Bard; identifies Veldrin’s hat and joins the balloon expedition. The claims do not establish his actual class.

- **[[The Penny Drops]] (Session 82):** His illusion drops after the aerial emergency, revealing a metallic skeleton recognized as Grayson. Returns to Active status with the Material Plane group; how he returned is not fully established. Owner confirms that Grayson remains human and was level 16 at this checkpoint; later S87 evidence supports a Warlock component, not exact distribution.

- **[[Daniel's Last Session]] (Session 83):** Hands Thornwick’s axe to Weary for eventual return, explains his personal life-force orb and alleged break with Xerac; consumes Charles VII’s remains and reforms at 1 HP on four occasions. Casts eighth-level Modify Memory on Wasabi.
- **[[Anyone and Everyone]] (Session 84):** Retrieves the transformed axe but cannot attune; seals the cleaner’s door with raw magic at a cost of **eight years of orb integrity**. Explains that his soul supplies personality and the orb handles much of his thinking. Describes past work on levels 3–4.
- **[[The Scales Tip]] (Session 85):** Falls under a modified Danse Macabre command until the death crystal is destroyed. Attempts to consume freed souls and takes **62 radiant damage**; carries Diane and Weary through necrotic traps safely, collects an unidentified scroll and a vial of blood.

- **[[Mother's Wrath]]** — Guides companions using knowledge of the two coliseums, underground beast storage, and former vendors, guards and spectators. Attempts to blend with the audience in S87; is paralyzed and protected by Qhira’s Resilient Sphere in S88. Advances to **level 17** with the Material Plane party.

- **[[Krack a Lackin]] (Session 89):** Collapses in antimagic; reforms and repacks ejected possessions. Identifies the forge hammer and scroll; receives **two pieces of necrotic alloy** (Ben’s December 21 retrospective confirmation).
- **[[Experimental Gloryholes]] (Session 90):** Infuses his flintlock using corrupted faith; discovers his former security authorization has been revoked, for an unknown reason. Teaches Hisirdoux the runes and helps destroy the death crystals.

- **[[Campaigns/Sands of Desolation/Session Journal/Lich, Please|Lich, Please]] (Session 91):** Investigates the chained experiment, takes nine introductory necromancy volumes, and determines with **[[Insight]] 18** that the defeated lich was a copy. His bones heat and some metal reinforcement melts away; the Fox’s cursed coins fall out and a new mark confirms direct service to [[Hostility]]. Takes nonmagical honor guard armor. In the post-session scene he breaks an elemental crystal and retains its fragment; the release deals **85 raw arcane damage**, apparently dropping him to zero HP before rapid recovery. No death or successful firearm infusion established.

### Return, former service and physiology
- The S21 skeletal form predates the S82 metallic skeletal revelation; cause, exact transformation and relationship between forms unknown. Bartemous Barry Bardington is an alias, not an additional person; claimed Wizard/Bard and age 45 are not verified build or age.
- S23 disappearance following Havoc exchange, Weary's soul restored. S83 Grayson reports release by a being seeking chaos and war; no exact agreement/patron established. Former service to Xerac and pursuit are his testimony, not contemporary allegiance; Skeletor as his former master's master is not a universal hierarchy.
- S83–84 personal orb supplies life-force and much cognition, soul supplies personality (his explanation). Distinct from assembled orb stolen by Skeletor. Consumption of magical beings sustains him by his account; four 1 HP reassemblies do not establish invincibility. Eight years of orb integrity spent sealing door, not known biological lifespan or restored. Necrotic immunity, radiant vulnerability, removable skull and antimagic disruption demonstrated; no new permanent item loss.
- S83 conflict with Wasabi: swears he seeks freedom and alters Wasabi’s memory at eighth level to redirect blame toward Xerac. Wasabi's death/rebirth is not solely attributable to Grayson. No intent to consume allies inferred. Prior Necropolis service on levels 3–4; he does not recall seeing Anyone/Everyone created. S87 ethereal audience and S90 revoked authorization, reasons unverified.
- S21 unidentified coin distinct from later Fox coin. Counterfeit deck retained S89; Axe of the Dwarven Lords loaned to Wasabi, transformed, returned to Grayson’s custody S84, failed attunement. No confirmed death crystals; receipt of two pieces of necrotic alloy in S89 is player-confirmed, with later use or custody unknown.

## Additional Details

### Homebrew curse (player confirmed)

Grayson has a special curse that **reverses the rolled face on a die for 24 hours, before modifiers**. On a d20, a natural result `n` becomes `21 - n` (for example, 17 becomes 4, then the normal Perception bonus is added). Wiley confirmed in November 2026 that Grayson used this curse on Weary; it explains Weary's Session 15.5 “converted luck” note. The activation timing is not established by that recollection.



### Unique Abilities

**Mechanical build and physiology (OOC):** Human, level 17 at S88. Current Warlock component supported by S87; see the build provenance below. The personal life-force orb is distinct from the party's Rejuvenation Engine; by his account it sustains life and much cognition. Four S83 reassemblies at 1 HP, S89 collapse in antimagic with reassembly outside it, necrotic immunity and radiant vulnerability are documented, not universal invincibility. Eight years of orb integrity were spent on the S84 door, not a proven lifespan cost. Devil's Sight and removable skull are established; exact recovery limits and class distribution remain unknown.

### Inventory

**Current build (OOC):** Human Warlock was his historical build. Owner confirms his race remains human; the Material Plane party advanced to level 17 in S88. S87 Part 3 TXT 567, 579–583 explicitly discusses his AC as a Warlock, metallic skeleton/light armor proficiency and a Warlock reaction spell; supports a current Warlock component alongside prior Devil’s Sight evidence. Other class levels, subclass and exact patron mechanics remain unverified; direct service to Hostility is confirmed in S91 without establishing a subclass change; this does not establish an exclusive single-class build. “Magic” may have been a table joke or transcription artifact; it is not a canonical alias. *Source: [[Dying for Pie]]; [[Batch 26 - Reconstruction Record]].*

**Current physiology (S83–85):** personal life-force orb distinct from the assembled orb stolen by Skeletor; reassembly via revealed surges, necrotic immunity, radiant vulnerability, Devil’s Sight, removable skull containing Bag of Holding. Restoration of orb integrity and exact class mechanics remain unknown.

**Custody:** [[Campaigns/Sands of Desolation/Other/Axe of the Dwarven Lords|Axe of the Dwarven Lords]] (transformed; attunement unsuccessful; recovered S84; still holds it per December 27 owner confirmation), unidentified old Undercommon scroll (banshee reference; up to ten targets), vial of boiling blood from Xerac’s shrine. No death crystal fragments acquired as of S85. The elemental fragment acquired in S91 is distinct. *Source: A45–49 and approved Sessions 83–85; [[Batch 25 - Reconstruction Record]].*

**S89–90 inventory and physiology:** Antimagic expelled contents of his Bag of Holding and glove, including a corpse, [[Campaigns/Sands of Desolation/Other/Counterfeit Deck of Many Things|Counterfeit Deck of Many Things]], two Potions of Hill Giant Strength, a Potion of Growth, Rod of the Pact Keeper and firearm; no permanent loss established. His [[Campaigns/Sands of Desolation/Other/Grayson's Infused Flintlock|infused flintlock]] gained **3 charges**, each for **1d10 additional necrotic damage** (Zach clarification; recharge/duration unknown). Ben confirms Grayson received **2 pieces of necrotic alloy** in S89; later consumption or transfer is not established. [[Reconstruction/Sands of Desolation/Sources/DM & Player Clarifications/2026-12-21 Ben - Supplemental Questions.txt|Ben’s December 21 responses]]; [[Reconstruction/Sands of Desolation/Production Supplemental Updates/2026-12-21 - Production Supplemental Update|December 21 Production supplemental update]].

> [!warning]- Stage 2 — restricted supplemental evidence
> Stage 2 reconciliation favors Zach’s contemporaneous record that Potion Mix #5 was consumed in S20 over Wiley’s tentative later conflicting recollection. Effects, exact modifiers and duration are not verified.

> [!note]- Historical character metadata (OOC)
> Earlier alignment field: **Neutral Evil**. Unverified legacy classification, not a current confirmed alignment.

> [!warning]- December 15, 2026 — player-only clarification
> Wiley states that Grayson was never told the location of Xerac’s phylactery (approximately 09:25–09:45). A hunch is mentioned, but no location is established. This does not determine whether Grayson could independently investigate it or what he has subsequently learned. Do not conflate Xerac’s phylactery with Grayson’s own life-force orb. [[Reconstruction/Sands of Desolation/Production Supplemental Updates/2026-12-15 - Production Supplemental Update|December 15 Production supplemental update]].

**S91 appearance and inventory:** New skeletal shoulder and elbow spikes and clawed appearance after loss of metal reinforcement. Nine-volume introductory necromancy set, nonmagical honor guard armor, and [[Necropolis Elemental Crystal Fragment]] acquired. His Fox-associated coins are lost. Mason confirms Grayson still holds the transformed [[Axe of the Dwarven Lords]]; the possible transfer discussed in S91 is not established. No attunement or new weapon properties confirmed. The fragment is not established as a Death Gem.

> [!warning]- Session 91 — supplemental character mechanics and historical dealings (OOC)
> AC remains **16**; psychic resistance, not immunity, confirmed. Cannibal Patron discussion indicates advantage on Medicine checks specifically to estimate a target’s current HP and a level + Charisma modifier consumption threshold; exact revised wording and Iron Gut’s poison-related feature await confirmation. DM ruling regarding Disguise Self was discussed for Grayson’s skeletal appearance; no universal spell-rule change inferred. The prior casino dealings with Havoc, withdrawal of aid and current Demon Royale condition are separately documented. Direct service to Hostility does not establish a formal Chosen appointment or changed alignment.
>
> *Source: [[Reconstruction/Sands of Desolation/Live Session Records/Session 91 - Reconstruction Record|Session 91 reconstruction record]].*

> [!warning]- December 27 — reported change of target (OOC)
> Emily reports that rather than killing Graves, Grayson now has to kill Xerac (Mason identifies the referred-to lich). This is a reported change of objective, not proof of the specific terms of Hostility’s service, a transfer of the Chosen title, or a new encounter. The route, motive and consequences are unresolved. [[Reconstruction/Sands of Desolation/Sources/DM & Player Clarifications/2026-12-27 - Post-Review Owner Relay|December 27 owner-relayed clarifications]].
