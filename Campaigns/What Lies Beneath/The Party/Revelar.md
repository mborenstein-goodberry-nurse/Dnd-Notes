---
type: Creature
subtype: PC
date: 10-23-2026
campaign: What Lies Beneath
world: What Lies Beneath
player: Dalton
race: "[[Elf|Drow]]"
class: "[[Rogue]]"
subclass: "[[Assassin]]"
level: 7
status: Active
statusAsOf: "[[Through the Eyes of Creation]]"
home:
location: "Forest beneath [[Xurxus's Capital]]"
affiliations:
  - organization: "[[Church of Xurxus]]"
    status: Active
    certainty: Confirmed
    role: Agent of the church/council (self-described)
relations:
  - person: "[[Kiara Bashara]]"
    type: Traveling companion
    certainty: Confirmed
  - person: "[[Xurxus]]"
    type: Patron deity
    certainty: Confirmed
aliases: []
summary: A drow operative devoted to Xurxus, traveling with Kiara to recover a stolen artifact.
image:
tags: []
---
# Revelar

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

Revelar is a **drow** and a level 5 adventurer. His frontmatter identifies him as a [[Rogue]], consistent with his actions during Session 2. In the introductory roleplay, he appeared with pale gray skin and white hair, wearing a red hood and mask, a tattered crimson cloak, and carrying a crossbow, blades, and vials. These details come from his supplied character artwork and roleplay presentation.

## Background & History

Revelar serves **[[Xurxus]]** and describes himself as the church or council's **“viper,”** going wherever they direct him. He also describes himself as a killer for hire. His past, exact position in the church, and the scope of his assignments are not yet known.

Xurxus selected Revelar alongside **[[Kiara Bashara]]** to recover a stolen artifact. They have arrived in **[[Stal'hgite]]**, in the Iron Hills, to seek the **Keeper of Knowledge**, beginning with the local tavern.

## Personality & Motivations

Revelar is pragmatic and comfortable discussing lethal force. He speaks with dry humor; in the introductory roleplay he complained about the brightness of the sunlight and drew his cowl over his head.

He and Kiara appear to disagree on the boundaries of mercy. When Kiara insisted she must offer mercy even to suspected goblin thieves, Revelar suggested they may have **“differing definition of what we call mercy.”** He nonetheless accepted that their tenets differ and emphasized their shared assignment.

**Current objective:** Fulfill Xurxus's instruction to recover the stolen artifact. His deeper personal motivations remain unknown.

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

- **[[Kiara Bashara]]:** Fellow chosen follower of Xurxus and current traveling companion. Their contrasting views on mercy are apparent, but they share the mission.
- **[[Xurxus]]:** Deity he serves; Revelar describes himself as an operative of the church or council.

## Campaign History & Knowledge
### Before Session 1
- Xurxus assigned Revelar and Kiara to recover a stolen artifact that could have dire consequences in the wrong hands.
- Revelar referred to the artifact as **“volatile”**; this is his characterization, not a confirmed property.
- Goblins are suspected of involvement, but their responsibility is unconfirmed.
- The pair were directed to find the Keeper of Knowledge in Stal'hgite, beginning at the tavern.
- In introductory conversation, Revelar and Kiara recognized their different approaches to mercy.

### Session 1 — [[Leaky Tights to Freaky Fights]]
Revelar accompanied [[Kiara Bashara]] to the Leaky Tights, where he challenged the tavernkeeper's inflated price for a barrel of ale. At [[Darian Pageweather]]'s library, he reacted suspiciously to [[Nox]] and threatened them with a crossbow before the confrontation was defused. Darian supplied a lead to the artifact's location in a cave near the orc lands.

At the cave, Revelar participated in the first fight after the goblins accepted a barrel of poisoned ale. He subsequently killed the goblins who had fallen unconscious, an action sharply at odds with Kiara's preference for mercy. Later he used a disguise, taking the appearance of a goblin named Joe, and relied on his [[Hat of Disguise]] (presented as a cloak or cape). During the confrontation with the goblin leader, he cast [[Darkness]].

The party briefly saw the artifact in the goblin leader's possession before a grotesque aberration appeared carrying it. Revelar joined the pursuit and was among those displaced into an unfamiliar wasteland. The mission to recover the artifact remains unfinished.

### Session 2 — [[The Things That Haunt Us]]
Revelar was pulled into a river of black ichor while trying to obtain a sample and was freed with Kiara's help. In his vision he entered a familiar forest, fell into a cave, and confronted a huge spider that he addressed as though recognizing it. After defeating the creature, he deliberately extended its suffering, saying, **“You suffer as I suffer.”** He ignored unseen voices pleading for release and accusing him of trapping them, telling them they would learn as he had. The spider's identity and any correspondence to Revelar's real past remain unconfirmed.

### Questions to follow
- What is Revelar's professional background?
- What exactly does his role as the church or council's “viper” involve?
- How does he interpret Xurxus's principle of balance?

### Session 3 — [[Through the Eyes of Creation]]
Revelar used poison, stealth, and close-range attacks against the [[The Mind Gourger|Mind Gourger]]. He tasted ichor from its wounds and later noticed that [[Xethra]]'s ichor seemed similar but radiantly glimmering. His attempts to draw her blood without permission were stopped. Later dialogue suggests she pricked her own finger, but the transcript does not establish whether Revelar received a sample. He **accepted** her proposal to see the surface through his eyes, despite his continued association with [[Church of Xurxus|Xurxus's Church]]. His understanding of that tension is not established. A character-specific subclass was announced, with details pending.

## Additional Details

### Information awaiting confirmation
- Player name, class, hometown, and personal history.
- Whether “killer for hire” describes formal employment by the church or a broader profession.
- Exact details of the artifact and suspected thieves.

### Roleplay reference
Revelar presents a practical, unsentimental counterpoint to Kiara's idealism. Do not assume he is hostile to her: their introductory exchange established disagreement alongside cooperation.

**Player-only DM clarification:** Revelar received a **pass** despite following a route the DM had not anticipated. This is not proof that the cruelty was morally endorsed or that the depicted spider was historical.

**Follow-up:** What did he recognize, and who were the pleading voices?
