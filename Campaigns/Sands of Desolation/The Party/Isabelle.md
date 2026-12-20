---
type: Creature
subtype: PC
date: 04-17-2026
campaign: Sands of Desolation
world: Astodan
player: Ben
race: '[[Human]]'
class:
- '[[Druid]]'
- '[[Cleric]]'
subclass:
- '[[Circle of Wildfire]]'
- '[[Peace Domain]]'
level: 16
startingLevel: 11
status: Retired
attitude: Helpful
statusAsOf: '[[Old Friends, New Allies|Old Friends, New Allies]]'
home: null
location: '[[Sirvanna|Sirvana]]'
affiliations:
- organization: '[[House Veldrama]]'
  status: Unknown
  certainty: Confirmed association; exact legal or familial connection unknown
  role: Former monarch associated with the house and its reunification campaign
relations:
- person: '[[Falatir]]'
  type: Husband
  certainty: Confirmed
- person: '[[Worlds/Astodan/People/Giles McCreedy|Giles McCreedy]]'
  type: Former royal guard and political supporter
  certainty: S42 recognition and Wiley clarification; signed treaty custody, no confirmed current office
- person: '[[Campaigns/Sands of Desolation/The Party/Kona Threeman|Kona Threeman]]'
  type: Political ally and fellow adventurer
  certainty: S43–45 outreach and pamphlets; no formal House membership inferred
aliases:
- Isabelle Veldrama
summary: Falatir’s wife and former adventurer; retired in Session 79 to address turmoil in Sirvana with her autodog.
image: '[[z_Assets/Sands of Desolation/Isabelle.jpg]]'
tags: []
party: Material Plane
---
# Isabelle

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

**Level history (OOC):** Starting level 11 (Session 10); level 13 at the Session 37 reconstruction checkpoint; final adventuring level 16 at retirement (S79), based on shared party progression. Level 11 is the last confirmed party milestone before her introduction; level 12 is possible if awarded before Session 11. Working level 14 at Batch 14 (exact award session unverified).

Isabelle Veldrama is a [[Human|human]] druid, [[Falatir]]'s wife, and Ben's replacement party character. Her physical appearance, age, and distinctive clothing are **not reliably described** by the surviving reconstructed sources. Her abilities involve animal companions and at least one primordial or wildfire-associated companion; her recorded subclasses are Circle of Wildfire and Peace Domain.


## Background & History

Isabelle had a life with Falatir before the campaign's events. She died under circumstances she could not fully recall, prompting Falatir's search for fragments of her soul. In a private dream or recovered memory, she experienced an earlier formal gathering, an arrow striking her chest, and dying in someone's arms. The killer's identity was not established; the recollection included an indistinct figure with dark hair.

Falatir gave up his own life in connection with Isabelle's return, after which she joined the adventuring company. **The exact mechanism remains uncertain; her restoration was still incomplete at the latest established checkpoint.** A powerful, unnamed dark visitor later *claimed* that only two of five soul fragments had been collected and that Falatir had entered servitude through his bargain. That account is testimony from the visitor, not independently established fact. Narci restored memories, not another soul fragment, S19. S27 Isabelle recovered the Sovereign-chamber fragment; S52 Wiley confirmed three of four recovered (initial card, Xerac, Sovereign), leaving one unresolved.

Isabelle’s possible ties to the former monarchy of [[Sirvanna|Sirvana]] were raised early and not established then. Session 42 establishes her former royal title through the tavern encounter. She found the technology of [[Anvil's Flame]] strikingly unfamiliar and researched Sirvanna's past to understand her place in the present world.

Ben recalls that [[House Veldrama]] existed before Isabelle’s rise. She was an ordinary girl of modest means before coming to power through Falatir’s attraction to her. The exact political mechanism and whether she was born into the house are not established. Narci’s S52 account from her mentor describes peace talks with the sorcerer/Scorpinox kingdom before Isabelle’s death and the kingdom fragmenting afterward; neither the killer nor Arcana Unleashed’s intent is established. Isabelle Veldrama is distinct from Queen Isabel Griffin of the Griffin Empire. *Source: [[2026-12-10 Batch 21 Supplemental Clarifications]].*

## Personality & Motivations

- **Find Falatir and recover her past.** She declined Diane's offer to leave the dangerous expedition, hoping to recover missing memories and learn what had happened to her husband.
- **Cautious curiosity.** She was unsettled by unfamiliar machines but explored their potential, consulting her animal companions and commissioning a steel defender.
- **Protective of her companions and wary of bargains.** Her animals reacted with hostility or fear toward Thornwick. Isabelle remained cautious of him and challenged his apparent willingness to engage with an unknown dark entity, warning that even agreeing to its games might carry consequences.

Drawing on her experience as a former monarch, she recognizes signs of tyranny and widespread fear in Griffin Home.

Her intended political structure for a reunified [[Sirvanna|Sirvana]] is a **Syndicalist Republic**, as confirmed by Ben. This is her goal, not an established present government.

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




- **[[Falatir's Sacrifice]] (Session 9):** The original summary names Isabelle in connection with [[Falatir]]'s sacrifice, but the precise moment of her introduction and what the party learned are not preserved.
- **[[Isabelle 2, Electric Boogaloo]] (Session 10):** Joins the company as [[Falatir]]'s wife and Ben's new PC. Demonstrates animal-companion and wildfire-related druidic abilities. Her creatures react uneasily to [[Thornwick]]. A possible former connection to [[Sirvanna]]'s royalty is raised but not established.
- **[[Amorphous Dreams]] (Session 11):** Feels out of place amid [[Anvil's Flame]]'s advances, researches [[Sirvanna]], and commissions a steel defender for 500 gp. In a private dream, recalls being killed by an arrow and dying in someone's arms; the attacker's identity remains unknown.
- **[[We Meet the Fox]] (Session 12):** Receives her commissioned steel defender, which bonds to her. Declines [[Diane]]'s offer to leave the quest, determined to learn about her restoration and locate [[Falatir]]. An unnamed dark visitor claims her soul is only partially restored and Falatir is bound in service. Isabelle objects to the visitor's proposed games and bargains.

- **[[Travel & Lore for Weary]] (Session 19):** [[Narci]] restored some of Isabelle's memories but said Isabelle had returned too early and remained incomplete. **No missing soul shard is documented as recovered**, and the restoration remains unresolved.
- **[[Into the Fiery Butthole]] (Session 20):** Listed among the company traveling into the [[Luciferian Caldera|Caldera]]. The reviewed session does not establish a separate substantive personal revelation for Isabelle.

- **[[Free of the Sword]]:** Among the companions investigating the obelisk and recovering a luminous figure, according to the following session's recap.
- **[[A Soul of Light]]:** Rejoined the rest of the company near the [[Luciferian Caldera|Caldera]] rim and remained involved as they prepared to descend.

- **[[Leaving the Battlefield]] (Session 27):** Operates [[The Sovereign|the Sovereign]]'s control panel, releasing the suspended woman's body. An ornate case then yields a soul fragment that Isabelle reabsorbs. She feels more complete and remembers a possible earlier encounter with the Pirate King at a ball, but the timing and identity details remain unsettled; she does **not** tell the others these private impressions.

- **[[Infinidungeon Explorers]] (Session 29):** Rode her steed during the [[Dracohydra]] encounter and helped [[Noisy Owlbear|Owlbear]] investigate the magical seeds.
- **[[We Be Fishing]] (Session 31):** Found seven beans with [[Noisy Owlbear|Owlbear]]; retained the [[Campaigns/Sands of Desolation/Other/Bag of Beans|Bag of Beans]] after one was planted, leaving six on the recorded evidence.

- **[[A Whole Thang]] (Session 34):** Attempts to help [[Noisy Owlbear|Owlbear]] during the border incident.

- **[[Death of a Wanderer]] (Session 36):** Identified by [[Noisy Owlbear|Owlbear]]’s corpse as the key to the [[The Spirit Walk|Spirit Walk]]. This is information learned by [[Diane]]; Isabelle’s attendance is not established.

- **[[Highlander Rules]] (Session 40):** Returns to the company and identifies [[Godric Griffith]] in the Arcana Unleashed portrait (corrected identification).

- **[[We Invent Consent]] (Session 42):** [[Giles McCreedy]] recognizes Isabelle as the former Queen of Sirvana. The party learns that her title can be used to seek reunification after the kingdom fragmented following her death. Giles formerly served as her royal guard; the Pirate Kingdom is excluded from reunification.

- **[[We Forget Consent]] (Session 43):** Goldsmare public supports her restoration; sends ravens toward Sun Home and Arbiters of Reason.

- **[[Touching Kona's Wood]] (Session 44):** Objects to delaying travel for pamphlet distribution.

- **[[The Meetings Keep Dragon On]] (Session 45):** Revises pamphlets, states political objectives and wins the assembled delegations’ support; Damien’s historical testimony persuades the Dominion; all assembled leaders sign the treaty before the attack.

- **[[Perserverance]] (Session 46):** The summit leaders die in the attack. All assembled leaders signed before the attack; treaty reportedly survives. Quest remains active.

- **[[Perserverance]] (Emily’s clarification):** Must find a way to drag the unconscious Damien/Soren and their injured shared body to safety after Arthur’s extraction.

- **[[Zach Dies Again]] (Session 47):** Repairs the damaged cart with [[Mending]]; discusses lore with [[Joseph Caldwell]] (Wiley tentatively recalls a discussion of heritage; exact content unknown). Draws from the [[Campaigns/Sands of Desolation/Other/Deck of Many Things|Deck of Many Things]] and gains one question to ask the universe (likely Vizier; use not established).

- **[[When you mess with the Bean]] (Session 48):** Attendance is tentatively recalled; no specific combat action recovered.

- **[[The Whole Burrito]] (Session 49):** Visits a temple in [[Renline]]; meets a Tortle and finds records written in Draconic.

- **[[Code Names for Gay Sex]] (Session 50):** Researches historical connections at the Renline temple and retains a manuscript of unknown contents. Retrieves Weary on her steed after the wish scatters the party.

- **[[Campaigns/Sands of Desolation/Session Journal/Pong Lenis|Pong Lenis]] (Session 51):** Accepts custody of Jingles’s intact nose jar and takes living armor for the night; further attunement unconfirmed.

- **[[Lore Galore]] (Session 52):** Commissions transformation of her Instrument of the Bards from a bandore into a lyre at [[Terry's Tabernacle]]: **25 GP** paid, **25 GP** outstanding; delivery and lyre subtype unconfirmed. States her objective of restoring her soul; **three of four fragments recovered** (initial card, Xerac, Sovereign). See [[Restore Isabelle's Soul]]. Recounts the Fox’s claim about Falatir and hears [[Narci]]’s mentor-derived account of her death and Sirvana’s fragmentation. The claim about Falatir remains unverified; see [[What Became of Falatir]].

- **[[Let us Battle!]] (Session 53):** Identifies the northern wall as likely first target; directs her companion to watch the other gates and casts Entangle.

- **[[The Battle Rages On]] (Session 54):** Present in the northern and east-gate fighting.

- **[[Bring Back Bang!]] (Session 55):** Uses Dispel Magic on an opponent’s weapons during the gate defense.

- **[[Thornwick Fingered Gideon... TO DEATH!!!]] (Session 56):** Likely present at the final battle (DM recollection); individual actions unknown.

- **[[The Gay Clicker]] (Session 57):** Assigned to the Material Plane party at the formal split; all characters advance to **level 16**.

- **[[All the Homies love Garth the Guild Guard]] (Session 58):** Travels with the Material Plane party to the Griffin Empire and stops in Bloomsburrow.

- **[[All the Homies love Garth the Guild Guard]] (Session 58):** A **Natural 1** Religion check leads to sensing the amulet; a subsequent **Religion check of 29** identifies the power as neither benevolent nor malevolent at that moment.

- **[[Collin Fucks Me In-Game]] (Session 62):** Her fiery companion and Emboldening Bond support Wildfire Druid / Peace Cleric (player agrees). Her bird is killed during Collin’s confrontation; likely plants the bean that creates a blue campfire.

- **[[Hit the Ground Running]] (Session 68):** Recognizes the danger of Jimminey’s concealed infernal contract as he signs it and witnesses Biara’s exposure. The other successful Insight check’s attribution remains uncertain.

- **[[Corrupted Castle Calamity]] (Session 69):** Commands [[Weary]] to end concentration on Reverse Gravity on his next turn.

- **[[What Goes Up, Must Come Down]] (Session 70):** Takes **42 psychic damage** and equal maximum HP reduction from Biara; uses Haste and Sanctuary during the battle. Helps rescue the genuine queen and secure promised support. Persistence of the HP reduction is not established.

- **[[Telephone with Emily (Missed Session)]] (Session 71):** Remains with [[Queen Isabel]] during the street fight. Ben fairly confidently recalls discussing Skeletor and the stolen hemispheres; Isabel wants them recovered. Later investigates the mysterious spine with [[Phoebe]].

- **[[Old Friends, New Allies|Old Friends, New Allies]] (Session 79):** Retires at **Level 16**, returns to [[Sirvanna|Sirvana]] with her autodog to help address turmoil there (Mason’s recollection of the canonical write-off). No political outcome assumed.

## Additional Details

### Unique Abilities

**Historical build (OOC):** Human, final working level 16 at voluntary retirement S79; starting working 11 (12 possible). Circle of Wildfire Druid / Peace Domain Cleric supported by fiery companion and Emboldening Bond in S62; player agrees, class split unverified. Haste and Sanctuary demonstrated S70. Fiery bird died in S62; continuation/resummoning unverified. S70 **42 psychic damage and 42 maximum HP reduction**; no established permanence or current HP. No additional class inferred from commissioned construct or spells.

### Inventory

- Unnamed autodog (steel defender commissioned for 500 gp S11, bonded S12) accompanied Isabelle to Sirvana S79. Its full individual stats and bond mechanics are unknown; do not infer Artificer levels or create a separate note.
- [[Campaigns/Sands of Desolation/Other/Deck of Many Things|Deck of Many Things]] question (likely Vizier) gained S47; use unconfirmed. Living armor taken for the night S51; continued use/attunement unknown. Jingles's intact nose jar entrusted S51.
- Instrument of the Bards bandore-to-lyre commission S52: **25 gp paid, 25 gp outstanding** at that checkpoint; delivery, subtype and later custody unknown.
- Remaining [[Campaigns/Sands of Desolation/Other/Bag of Beans|beans]] after S31 retained by Isabelle; likely one planted S62, exact remaining stock unknown. Soul fragments three of four recovered, not a complete restored-soul mechanic.

> [!warning]- ✧ Out-of-Character / Reconstruction Provenance
> - **Source scope:** Reconstructed Sessions 9–12 and Batch 4 review. Session 10 has only its original short journal; Session 11–12 details were reconstructed from recordings and reviewed notes.
> - **Not independently established:** Isabelle's physical appearance, exact death circumstances or killer, her exact class-level split (Wildfire/Peace supported, not independently inspected), and the exact fate of Falatir. The Session 52 clarification establishes four fragments, three recovered; the older five-fragment claim is preserved as attributed testimony.
> - **Identity boundary:** The dark visitor was later identified as [[The Fox|the Fox]] out of character, but did not introduce itself to Isabelle by that name during Session 12. Keep the visitor's claims attributed.
> - **Chronology:** The specific words exchanged when Isabelle joined in Session 10 are unrecorded. Do not project later explanations back into Sessions 9–10.

**Autodog:** Her commissioned steel defender (Sessions 11–12) has no proper name; Isabelle calls it the autodog. *Source: [[2026-12-10 Batch 21 Supplemental Clarifications]].*

**Helm summit (Sessions 45–47, retrospective):** Ben recalls support from [[Sun Home]] and the Templars before the summit, believes all delegations ultimately supported her, and confirms all signed including Isabelle. The contract survived; Wiley previously identified [[Giles McCreedy]] as its custodian. This concerns Sirvana, not the Griffin Empire.

**Retrospective continuity:** Former reign before death; restoration S9–27; public recognition and reunification effort S42–46; continued travels and voluntary retirement S79. The signed agreement survived in Giles’s custody, but implementation, removal of Sylas and reunification are unestablished. Her proposed Syndicalist Republic is not an implemented government. Returned to Sirvana with her unnamed autodog; retirement does not resolve her missing soul fragment, Falatir’s fate, or political objectives. Narci’s counsel and restoration of memories do not establish a binding allegiance; Sylas’s opposition is political in this context.
