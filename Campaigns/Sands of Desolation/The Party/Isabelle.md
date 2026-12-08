---
type: Creature
subtype: PC
date: 04-17-2026
campaign: Sands of Desolation
world: Astodan
player: Ben
race: '[[Human]]'
class: '[[Druid]]'
subclass: null
level: 15
startingLevel: 11
status: Active
statusAsOf: '[[Campaigns/Sands of Desolation/Session Journal/Thornwick Fingered Gideon... TO DEATH!!!|Thornwick Fingered Gideon... TO DEATH!!!]]'
home: null
location: '[[Worlds/Astodan/Places/Gaia''s Cradle|Gaia''s Cradle]]'
affiliations:
- organization: '[[Worlds/Astodan/Organizations/House Veldrama|House Veldrama]]'
  status: Unknown
  certainty: Confirmed
  role: House member
relations:
- person: '[[Falatir]]'
  type: Husband
  certainty: Confirmed
aliases:
- Isabelle Veldrama
summary: Falatir's wife and Ben's replacement PC, who joined the party in Session 10.
image: '[[z_Assets/Sands of Desolation/Isabelle.jpg]]'
tags: []
---

# Isabelle

> [!fas-infobox] ✧ Party Member Overview
> ![[z_Assets/Sands of Desolation/Isabelle.jpg|240]]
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

## Description

**Level history (OOC):** Starting level 11 (Session 10); current/final level 13 at the Session 37 reconstruction checkpoint, based on shared party progression. Level 11 is the last confirmed party milestone before her introduction; level 12 is possible if awarded before Session 11. Working level 14 at Batch 14 (exact award session unverified).

Isabelle Veldrama is a [[The Wanderer's Guide to the Multiverse/Races/Human|human]] druid, [[Campaigns/Sands of Desolation/The Party/Falatir|Falatir]]'s wife, and Ben's replacement party character. Her physical appearance, age, and distinctive clothing are **not reliably described** by the surviving reconstructed sources. Her abilities involve animal companions and at least one primordial or wildfire-associated companion; the exact subclass is not confirmed.


## Background & History

Isabelle had a life with Falatir before the campaign's events. She died under circumstances she could not fully recall, prompting Falatir's search for fragments of her soul. In a private dream or recovered memory, she experienced an earlier formal gathering, an arrow striking her chest, and dying in someone's arms. The killer's identity was not established; the recollection included an indistinct figure with dark hair.

Falatir gave up his own life in connection with Isabelle's return, after which she joined the adventuring company. **The exact mechanism and completeness of her restoration remain uncertain.** A powerful, unnamed dark visitor later *claimed* that only two of five soul fragments had been collected and that Falatir had entered servitude through his bargain. That account is testimony from the visitor, not independently established fact.

Isabelle’s possible ties to the former monarchy of [[Worlds/Astodan/Places/Sirvanna|Sirvana]] were raised early and not established then. Session 42 establishes her former royal title through the tavern encounter. She found the technology of [[Worlds/Astodan/Places/Anvil's Flame|Anvil's Flame]] strikingly unfamiliar and researched Sirvanna's past to understand her place in the present world.


## Personality & Motivations

- **Find Falatir and recover her past.** She declined Diane's offer to leave the dangerous expedition, hoping to recover missing memories and learn what had happened to her husband.
- **Cautious curiosity.** She was unsettled by unfamiliar machines but explored their potential, consulting her animal companions and commissioning a steel defender.
- **Protective of her companions and wary of bargains.** Her animals reacted with hostility or fear toward Thornwick. Isabelle remained cautious of him and challenged his apparent willingness to engage with an unknown dark entity, warning that even agreeing to its games might carry consequences.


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

- **[[Campaigns/Sands of Desolation/Session Journal/Falatir's Sacrifice|Falatir's Sacrifice]] (Session 9):** The original summary names Isabelle in connection with [[Campaigns/Sands of Desolation/The Party/Falatir|Falatir]]'s sacrifice, but the precise moment of her introduction and what the party learned are not preserved.
- **[[Campaigns/Sands of Desolation/Session Journal/Isabelle 2, Electric Boogaloo|Isabelle 2, Electric Boogaloo]] (Session 10):** Joins the company as [[Campaigns/Sands of Desolation/The Party/Falatir|Falatir]]'s wife and Ben's new PC. Demonstrates animal-companion and wildfire-related druidic abilities. Her creatures react uneasily to [[Campaigns/Sands of Desolation/The Party/Thornwick|Thornwick]]. A possible former connection to [[Worlds/Astodan/Places/Sirvanna|Sirvanna]]'s royalty is raised but not established.
- **[[Campaigns/Sands of Desolation/Session Journal/Amorphous Dreams|Amorphous Dreams]] (Session 11):** Feels out of place amid [[Worlds/Astodan/Places/Anvil's Flame|Anvil's Flame]]'s advances, researches [[Worlds/Astodan/Places/Sirvanna|Sirvanna]], and commissions a steel defender for 500 gp. In a private dream, recalls being killed by an arrow and dying in someone's arms; the attacker's identity remains unknown.
- **[[Campaigns/Sands of Desolation/Session Journal/We Meet the Fox|We Meet the Fox]] (Session 12):** Receives her commissioned steel defender, which bonds to her. Declines [[Campaigns/Sands of Desolation/The Party/Diane|Diane]]'s offer to leave the quest, determined to learn about her restoration and locate [[Campaigns/Sands of Desolation/The Party/Falatir|Falatir]]. An unnamed dark visitor claims her soul is only partially restored and Falatir is bound in service. Isabelle objects to the visitor's proposed games and bargains.

- **[[Campaigns/Sands of Desolation/Session Journal/Travel & Lore for Weary|Travel & Lore for Weary]] (Session 19):** [[Worlds/Astodan/People/Narci|Narci]] restored some of Isabelle's memories but said Isabelle had returned too early and remained incomplete. **No missing soul shard is documented as recovered**, and the restoration remains unresolved.
- **[[Campaigns/Sands of Desolation/Session Journal/Into the Fiery Butthole|Into the Fiery Butthole]] (Session 20):** Listed among the company traveling into the [[Worlds/Astodan/Places/Luciferian Caldera|Caldera]]. The reviewed session does not establish a separate substantive personal revelation for Isabelle.

- **[[Campaigns/Sands of Desolation/Session Journal/Free of the Sword|Free of the Sword]]:** Among the companions investigating the obelisk and recovering a luminous figure, according to the following session's recap.
- **[[Campaigns/Sands of Desolation/Session Journal/A Soul of Light|A Soul of Light]]:** Rejoined the rest of the company near the [[Worlds/Astodan/Places/Luciferian Caldera|Caldera]] rim and remained involved as they prepared to descend.

- **[[Campaigns/Sands of Desolation/Session Journal/Leaving the Battlefield|Leaving the Battlefield]] (Session 27):** Operates [[Worlds/Astodan/People/The Sovereign|the Sovereign]]'s control panel, releasing the suspended woman's body. An ornate case then yields a soul fragment that Isabelle reabsorbs. She feels more complete and remembers a possible earlier encounter with the Pirate King at a ball, but the timing and identity details remain unsettled; she does **not** tell the others these private impressions.

- **[[Campaigns/Sands of Desolation/Session Journal/Infinidungeon Explorers|Infinidungeon Explorers]] (Session 29):** Rode her steed during the [[The Wanderer's Guide to the Multiverse/Bestiary/Dracohydra|Dracohydra]] encounter and helped [[Campaigns/Sands of Desolation/The Party/Noisy Owlbear|Owlbear]] investigate the magical seeds.
- **[[Campaigns/Sands of Desolation/Session Journal/We Be Fishing|We Be Fishing]] (Session 31):** Found seven beans with [[Campaigns/Sands of Desolation/The Party/Noisy Owlbear|Owlbear]]; retained the [[Campaigns/Sands of Desolation/Other/Bag of Beans|Bag of Beans]] after one was planted, leaving six on the recorded evidence.

- **[[Campaigns/Sands of Desolation/Session Journal/A Whole Thang|A Whole Thang]] (Session 34):** Attempts to help [[Campaigns/Sands of Desolation/The Party/Noisy Owlbear|Owlbear]] during the border incident.

- **[[Campaigns/Sands of Desolation/Session Journal/Death of a Wanderer|Death of a Wanderer]] (Session 36):** Identified by [[Campaigns/Sands of Desolation/The Party/Noisy Owlbear|Owlbear]]’s corpse as the key to the [[Campaigns/Sands of Desolation/Mysteries/The Spirit Walk|Spirit Walk]]. This is information learned by [[Campaigns/Sands of Desolation/The Party/Diane|Diane]]; Isabelle’s attendance is not established.

- **[[Campaigns/Sands of Desolation/Session Journal/Highlander Rules|Highlander Rules]] (Session 40):** Returns to the company and identifies [[Worlds/Astodan/People/Godric Griffith|Godric Griffith]] in the Arcana Unleashed portrait (corrected identification).

- **[[Campaigns/Sands of Desolation/Session Journal/We Invent Consent|We Invent Consent]] (Session 42):** [[Worlds/Astodan/People/Giles McCreedy|Giles McCreedy]] recognizes Isabelle as the former Queen of Sirvana. The party learns that her title can be used to seek reunification after the kingdom fragmented following her death. Giles formerly served as her royal guard; the Pirate Kingdom is excluded from reunification.

- **[[Campaigns/Sands of Desolation/Session Journal/We Forget Consent|We Forget Consent]] (Session 43):** Goldsmare public supports her restoration; sends ravens toward Sun Home and Arbiters of Reason.

- **[[Campaigns/Sands of Desolation/Session Journal/Touching Kona's Wood|Touching Kona's Wood]] (Session 44):** Objects to delaying travel for pamphlet distribution.

- **[[Campaigns/Sands of Desolation/Session Journal/The Meetings Keep Dragon On|The Meetings Keep Dragon On]] (Session 45):** Revises pamphlets, states political objectives and wins the assembled delegations’ support; Damien’s historical testimony persuades the Dominion; all assembled leaders sign the treaty before the attack.

- **[[Campaigns/Sands of Desolation/Session Journal/Perserverance|Perserverance]] (Session 46):** The summit leaders die in the attack. All assembled leaders signed before the attack; treaty reportedly survives. Quest remains active.

- **[[Campaigns/Sands of Desolation/Session Journal/Perserverance|Perserverance]] (Emily’s clarification):** Must find a way to drag the unconscious Damien/Soren and their injured shared body to safety after Arthur’s extraction.

- **[[Campaigns/Sands of Desolation/Session Journal/Zach Dies Again|Zach Dies Again]] (Session 47):** Repairs the damaged cart with [[The Wanderer's Guide to the Multiverse/Spells/Mending|Mending]]; discusses lore with [[Worlds/Astodan/People/Joseph Caldwell|Joseph Caldwell]] (Wiley tentatively recalls a discussion of heritage; exact content unknown). Draws from the [[Campaigns/Sands of Desolation/Other/Deck of Many Things|Deck of Many Things]] and gains one question to ask the universe (likely Vizier; use not established).

- **[[Campaigns/Sands of Desolation/Session Journal/When you mess with the Bean|When you mess with the Bean]] (Session 48):** Attendance is tentatively recalled; no specific combat action recovered.

- **[[Campaigns/Sands of Desolation/Session Journal/The Whole Burrito|The Whole Burrito]] (Session 49):** Visits a temple in [[Worlds/Astodan/Places/Renline|Renline]]; meets a Tortle and finds records written in Draconic.

- **[[Campaigns/Sands of Desolation/Session Journal/Code Names for Gay Sex|Code Names for Gay Sex]] (Session 50):** Researches historical connections at the Renline temple and retains a manuscript of unknown contents. Retrieves Weary on her steed after the wish scatters the party.

- **[[Campaigns/Sands of Desolation/Session Journal/Pong Lenis|Pong Lenis]] (Session 51):** Accepts custody of Jingles’s intact nose jar and takes living armor for the night; further attunement unconfirmed.

- **[[Campaigns/Sands of Desolation/Session Journal/Lore Galore|Lore Galore]] (Session 52):** Commissions transformation of her Instrument of the Bards from a bandore into a lyre at [[Worlds/Astodan/Places/Terry's Tabernacle|Terry's Tabernacle]]: **25 GP** paid, **25 GP** outstanding; delivery and lyre subtype unconfirmed. States her objective of restoring her soul; **three of four fragments recovered** (initial card, Xerac, Sovereign). See [[Campaigns/Sands of Desolation/Quest Board/Restore Isabelle's Soul|Restore Isabelle's Soul]]. Recounts the Fox’s claim about Falatir and hears [[Worlds/Astodan/People/Narci|Narci]]’s mentor-derived account of her death and Sirvana’s fragmentation. The claim about Falatir remains unverified; see [[Campaigns/Sands of Desolation/Mysteries/What Became of Falatir|What Became of Falatir]].

- **[[Campaigns/Sands of Desolation/Session Journal/Let us Battle!|Let us Battle!]] (Session 53):** Identifies the northern wall as likely first target; directs her companion to watch the other gates and casts Entangle.

- **[[Campaigns/Sands of Desolation/Session Journal/The Battle Rages On|The Battle Rages On]] (Session 54):** Present in the northern and east-gate fighting.

- **[[Campaigns/Sands of Desolation/Session Journal/Bring Back Bang!|Bring Back Bang!]] (Session 55):** Uses Dispel Magic on an opponent’s weapons during the gate defense.

- **[[Campaigns/Sands of Desolation/Session Journal/Thornwick Fingered Gideon... TO DEATH!!!|Thornwick Fingered Gideon... TO DEATH!!!]] (Session 56):** Likely present at the final battle (DM recollection); individual actions unknown.

## Additional Details

> [!warning]- ✧ Out-of-Character / Reconstruction Provenance
> - **Source scope:** Reconstructed Sessions 9–12 and Batch 4 review. Session 10 has only its original short journal; Session 11–12 details were reconstructed from recordings and reviewed notes.
> - **Not independently established:** Isabelle's physical appearance, exact death circumstances or killer, her exact druid subclass, and the exact fate of Falatir. The Session 52 clarification establishes four fragments, three recovered; the older five-fragment claim is preserved as attributed testimony.
> - **Identity boundary:** The dark visitor was later identified as [[Worlds/Astodan/People/The Fox|the Fox]] out of character, but did not introduce itself to Isabelle by that name during Session 12. Keep the visitor's claims attributed.
> - **Chronology:** The specific words exchanged when Isabelle joined in Session 10 are unrecorded. Do not project later explanations back into Sessions 9–10.
