---
type: Creature
subtype: PC
date: 03-29-2026
campaign: Sands of Desolation
world: Astodan
summary: Yuan-ti Crown paladin and Hexblade warlock; seeks companionship and restoration with Aldren’s help.
status: Active
aliases: []
tags: []
attitude: Helpful
alignment: null
statusAsOf: '[[Quicky Licky Thornwicky]]'
player: Mason
race: '[[Yuan Ti]]'
class:
- '[[Paladin]]'
- '[[Warlock]]'
subclass:
- '[[Oath of the Crown]]'
- '[[Hexblade Warlock]]'
level: 17
home: null
location: '[[Shadowfell (Astodan)]]'
affiliations: []
relations:
- person: '[[Campaigns/Sands of Desolation/The Party/Aldren|Aldren]]'
  type: Friend and companion
  certainty: Confirmed S66 mutual commitments
image: '[[z_Assets/Sands of Desolation/Waffles Fight.jpg]]'
party: Shadowfell
startingLevel: 16
---
# Waffles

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

*Artwork by Dalton: Waffles casting Spirit Guardians during Shadows Over Mourn, likely in a fight against Chitines.*

A [[Yuan Ti]] adventurer of the homebrew Type 1 Malison variant, with a humanoid body and snake head; can assume a snake form. He is an [[Oath of the Crown]] paladin and [[Hexblade Warlock]]. His patron and altered tenets are preserved in restricted knowledge below. Thornwick detects unusual magic around him, and Frail Grim senses the lingering taint of [[The Fox]], suspecting a curse without conclusively identifying its nature. See the private evidence below.

## Background & History

Returns from Shadows Over Mourn and joins the Shadowfell group at the party split. Once a guardsman, he recounts being transformed into a snake by [[The Fox]] during the defense of a city, left alone in the [[Shadowfell (Astodan)|Shadowfell]], and eventually finding a route to the [[Material Plane]]. He took the place of a familiar for an adventurer who could not summon one before taking that adventurer’s place in the company following the companion’s sacrifice. His former companion asked him to accompany the group in their place. His former companion’s name is not established in this reconstruction.

> [!note]- Private character history (OOC)
> Waffles’s denial of a bargain in Session 66 was deliberately misleading. His player explains that the transformation resulted from a bargain to save his life and likely some friends; exact terms and beneficiaries are unknown. Wiley’s pre-session clarification describes Waffles as cursed and bound to the Fox’s will, repeatedly revived and sustained by him, reluctant to serve and ambivalent about his treatment. See [[2026-12-10 Batch 20 Session 66 Player Clarification]] and [[2026-12-10 Batch 20 Waffles Pre-Session 66 DM Clarification]]. The degree of magical control and party awareness remain uncertain.

## Personality & Motivations

Waffles works closely with his friend [[Aldren]], helping him perceive their surroundings and accompanying him during danger. The details of his personal affections and patronage remain in the restricted character-specific callout below. His broader motives remain incompletely documented.

He fears being alone again and treasures companionship. He promises to follow [[Aldren]]’s lead when confronting [[The Fox]], whether negotiating or fighting, and does not wish to betray his companions. Aldren offers to restore his desired form and prevent him becoming a minion of the Fox.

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



- **[[The Gay Clicker]] (Session 57):** Assigned to the Shadowfell party at the formal split; all characters advance to **level 16**.

- **[[We Go Under Mourn]] (Session 63):** Thornwick detects unusual magic resembling Wynn’s; it becomes less potent as Waffles moves away. Cause unestablished.

- **[[The Shadows Loom]] (Session 64):** Similar concentration detected again; not identified as inherently evil.

- **[[Castlevania]] (Session 65):** Frail detects the Fox’s lingering taint and suspects a curse, without determining its precise nature. Bernard suppresses his innate magic while restraining him.

> [!note]- Restricted S66 account
> - **[[Waffles cries after a rock]] (Session 66):** Shares his history with Aldren, Caspian and Damien/Soren, withholding the bargain. Aldren recalls witnessing his revival at the end of Shadows Over Mourn; Waffles promises to follow Aldren’s lead.

- **[[Rest in Embers]] (Session 67):** Investigates black flames at [[Ember's Rest]], helps [[Jonks]] and [[Thornwick]], and acquires a [[Shadow Sword]] and at least one [[Shadow Dagger]]. The company is marked in the Shadowfell. Whether the [[Light Bomb]] warning applies to him is unknown.

- **[[Here comes Trouble, and make it Double]] (Session 72):** The Fox severs the connection between his soul and legs, leaving them physically intact but unusable. Snake form remains mobile. Damien constructs [[Campaigns/Sands of Desolation/Other/Makeshift Leg Braces|braces]] allowing **half speed**, requiring **1 minute to don** or **1 minute to doff**; they fall away on transformation. The retained vampiric slug is lost for good.
- **[[Back from the Break!]] (Session 75):** Destruction of the first spire coincides with restoration of his right leg; left leg remains unusable. No full recovery established at the second spire.

- **[[Quicky Licky Thornwicky]] (Session 78):** Shadowfell party advancement to **Level 17** is confirmed in the opening recap (exact award timing unverified). Receives the Quicky Licky blessing and shared telepathic link.

### Companionship and affliction
- S64 inadvertently offends Aldren with a remark about a son witnessing his father's death and apologizes. S66 private account to Aldren, Caspian and Damien/Soren establishes his fear of solitude, wish not to betray companions and promise to follow Aldren in negotiating or fighting the Fox; earlier revival was witnessed by Aldren, not public.
- S72 Fox accusation that Waffles betrayed him is not proof; the spiritual injury leaves his physical legs intact. Ordinary healing and attempted divine aid do not restore function. Aldren recognizes the spiritual injury and carries him; Damien constructs braces. His attempt to conceal a parasite conflicts with his promise of truthfulness; slug permanently lost.
- S78 Quicky Licky grants Haste until the end of day and a shared mental link among Thornwick, Wynn, Waffles and Aldren only. The expected crash is not observed; warning about a second lick is not an experienced effect. No permanent benefit or further confirmed leg restoration.

## Additional Details

### Warped Oath of the Crown

> [!note]- Character-specific lore — player confirmation (December 10, 2026)
> The Fox is Waffles's warlock patron and warped his usual Crown tenets into the following (exact wording supplied by Mason):
> 1. Do not gossip about the Fox
> 2. The Fox's word is Law
> 3. Dying is gay
>
> Mason attributes Waffles's canonical romantic feelings for [[Aldren]] to these altered tenets. Whether Aldren reciprocates, whether the Fox can directly compel Waffles, the mechanical implications of the tenets, and when the wider party learned these details are not established. See [[2026-12-10 Batch 19 Waffles Supplemental Clarification]] for provenance. The generic subclass reference is unchanged.



### Unique Abilities

**Build (OOC):** Level 17 Crown Paladin 13 / Hexblade Warlock 4 (owner-confirmed), playable Type 1 Malison (homebrew Yuan-ti). See [[Waffles - Character Reference]] for feature actions, spells and equipment. Armor of Shadows / Thirsting Blade; custom pact-weapon three attacks, separate regular/pact spell pools; Con (Resilient), Wis and Cha saving throw proficiency. Aura of Courage confirmed; Snake Bite uses Dex. Shadow Sword's ranged bolt is not a melee hit for Divine Smite. No greater steed summoned; the vampiric slug is gone. S78 Haste and thought link temporary.

### Inventory

- [[Campaigns/Sands of Desolation/Other/Shadow Sword|Shadow Sword]] and at least **one [[Campaigns/Sands of Desolation/Other/Shadow Dagger|Shadow Dagger]]** (Session 67; player confirmed).
- [[Cloak of Displacement]] — Thornwick removes a strip; no loss of magical function established.

**Artwork:** Dalton’s `Waffles Fight.jpg` depicts a Shadows Over Mourn encounter, probably against Chitines. The winged serpents depict Waffles’s Spirit Guardians. Asset is embedded in this profile; local rendering remains unverified.

**Current build (OOC, owner-confirmed):** Level 17, Crown Paladin 13 / Hexblade Warlock 4. Two invocations: Armor of Shadows and Thirsting Blade. Under the custom campaign ruling, Thirsting Blade stacks with Extra Attack for **three attacks per Attack action with his pact weapon**, despite Warlock 4. Shadow Sword is likely the current pact weapon (formerly rapier). Snake Bite uses Dexterity for attack and damage. Proficient in Constitution (Resilient), Wisdom and Charisma saves; unexplained Strength proficiency removed by player. Aura of Courage is confirmed (standard Paladin 10 feature). No Greater Steed summoned yet. See [[Waffles - Character Reference]]. No separate Malison race note or additional Fox mechanics established.

> [!warning]- Stage 2 — restricted supplemental evidence
> Mason confirms the adventurer Waffles formerly accompanied was Mason’s previous Shadows Over Mourn PC. Preserve the relationship without assigning a name, creating another PC record or assuming an exact sacrifice chronology beyond the supplied account.

> [!note]- Historical character metadata (OOC)
> Earlier alignment field: **Lawful Neutral**. Unverified legacy classification, not a current confirmed alignment.
