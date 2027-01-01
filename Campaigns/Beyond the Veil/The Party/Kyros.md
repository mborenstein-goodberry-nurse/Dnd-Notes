---
type: Creature
subtype: PC
date: 01-01-2027
campaign: Beyond the Veil
world: Astodan
player: Emily
race: Tiefling (apparent)
class: "[[Wizard]]"
subclass: "[[Order of Scribes]]"
level: null
status: Active
statusAsOf: null
home: null
location: null
affiliations: []
relations:
  - person: "[[Hunter]]"
    type: Trusted companion; employer and protected traveling partner
    certainty: Assumed canon — first meeting and player clarification
aliases:
  - Ky
summary: Wealthy, masked scholar seeking a remedy for an unexplained affliction; travels with Hunter, who serves as his companion and protector.
image: "[[z_Assets/Beyond the Veil/Kyros.png]]"
tags: []
---

# Kyros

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

Kyros presents as a male gray-skinned tiefling, shorter than [[Hunter]], with a slender build, thick wavy black hair, pointed ears and two distinct dark, ridged horns curving upward and inward. His precise age is unknown to Hunter; Kyros has said he is much older than him.

**Appearance:** A fitted ivory porcelain full-face mask, decorated with fine gold filigree, a central emerald forehead jewel and dark eye openings. The lower mask follows the face rather than projecting outward like a beak; it has no expressive mouth. His elaborate, layered black robes have deep green accents, gold embroidered edges and motifs, emerald clasps, draped gold chains, tassels and a high collar. He wears black gloves and boots and keeps nearly all of his skin covered. His ornate book is a characteristic accessory. The attached standalone portrait is the revised design approved by Emily.

The mask never comes off around Hunter. Its fixed appearance makes Kyros's expressions difficult to read; voice, posture and gestures carry his reactions. He appears functionally capable of ordinary bodily movement and interaction. Hunter understands that Kyros has a mysterious, non-contagious, progressively flesh-eating illness.


## Background & History

Kyros is a wealthy, unusually knowledgeable scholar whose history is largely private. He travels in pursuit of information and objects that might help him address an unexplained, apparently life-threatening affliction. He has told Hunter that it began long ago and that he does not know how to explain it without reference to magic, which Hunter refuses to believe exists.

### Meeting Hunter — assumed canon

- Years after Hunter left Edgewood, Kyros approached him in a tavern and sought hired protection for an important, illicit acquisition. Hunter negotiated **30 gp plus his tavern tab**; Kyros accepted without bargaining.
- The meeting with the sellers turned hostile. Hunter protected Kyros and secured the transaction; Kyros helped create an opening when a seller took him hostage. The acquired parcel contained a plain, locked book that Kyros regarded as important.
- Hunter initially left in anger when Kyros attributed his situation to a curse and magic. The next morning he sought Kyros out at a café, where Kyros was reading the book, and learned that he was traveling to address an illness.
- Finding Kyros interesting, and recognizing that he needed protection, Hunter offered to accompany him in exchange for meals, ammunition and supplies as needed. He proposed mutual privacy regarding their respective histories. Kyros accepted.

This established their traveling partnership. The precise town, route and elapsed time from that meeting to campaign opening have not been established.


## Personality & Motivations

- Scholarly, highly articulate and curious; he pursues knowledge and tends to approach problems through research, observation and what he understands as magic.
- Wealthy and used to comforts, finer clothing and resources that Hunter has seldom enjoyed. His formal manners and literal approach can make ordinary interactions awkward.
- Struggles to read social cues and can be inadvertently tactless, particularly where class and differing life experiences are concerned. Emily clarified that this is social awkwardness and class blindness, not racial prejudice.
- Values directness and honesty over flattery or concealed resentment. He wants a companion who will tell him when he is wrong, even bluntly, rather than quietly deceive him.
- Protective of Hunter and increasingly capable of returning his teasing. Their contrasting capabilities are complementary: Kyros supplies scholarship, resources and arcane ability; Hunter supplies practical judgment, wilderness expertise and protection.
- Seeking a way to address his affliction, while maintaining privacy about his past. His full personal objectives are not known to Hunter.

Hunter regards Kyros as a trusted friend, not merely as his employer. He calls him Ky, Doll Face and other teasing nicknames, takes advantage of his wealth and expresses loyalty through action, protection, blunt advice and companionship. Their agreement is built on mutual privacy; Hunter does not need to know how Kyros's condition works in order to respect his privacy.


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

### Before Beyond the Veil — assumed canon

The first meeting and the terms of the partnership are recorded under [[#Background & History]]. Their pre-campaign relationship is established; no actual campaign session has occurred in the available record.

### What Hunter understands

- Kyros is both wealthy and apparently considerably older than Hunter; he prefers to keep his personal history to himself.
- He has an unknown, non-contagious, progressive flesh-eating illness and wears a mask at all times.
- He does not sleep and eats irregularly; Hunter encourages him to eat.
- Kyros considers magic real and practices what he calls wizardry. Hunter interprets such feats as mundane phenomena, tricks or other explanations and does not believe in magic.
- His investigations require travel, information and help navigating danger. Hunter offers protection while Kyros covers ordinary expenses under their agreement.

Hunter has no established knowledge of the cause of the affliction, the mask's workings, Kyros's true history, or his original nature. Do not import those facts into dialogue, deductions or party knowledge before they are actually revealed.


## Additional Details

- **Planned class:** [[Wizard]] — [[Order of Scribes]]. Emily has described a preference for psychic spells. The exact starting level, mechanical race, spell list, ability scores and inventory await Kyros's own character sheet/confirmation; the race entry represents outward appearance only.
- **Reference handling:** The approved portrait and descriptive design are usable for future artwork. Depictions of travel, banter, combat, mishaps and other scenes produced during character development are illustrative rather than assumed campaign events.

> [!note]- Possible pre-campaign continuity — fic only
> In *Hunter and Kyros Fic* (Draft 2), Kyros arranges a bath and clothing repairs for Hunter and the pair travel to Normal. Kyros's attempts to help, culminating in a gift of gloves, leave Hunter feeling patronized. Hunter rejects the gift, resists Kyros's attempt to magically calm him, and storms off. The Ivy Crew captures him; Kyros intervenes, secures his release, and recovers his belongings with him. In their reconciliation, Kyros acknowledges his social difficulties and explains that he values Hunter's company and needs direct feedback; Hunter apologizes and accepts the gloves. They begin to establish a more playful, reciprocal friendship.
>
> Emily used the glove incident as an example of the direct honesty she envisages Kyros valuing. The event chronology, specific confrontation, location, magic, gift and resulting dialogue nonetheless remain possible fic continuity, pending adoption. None is used to assert a current inventory gain, quest, status, or actual campaign encounter.

> [!warning]- ✧ Out-of-Character Knowledge — restricted, preliminary spoilers
> **Player-only information from Mason and Emily's character-development discussion, 31 December 2026–1 January 2027. This material is not known to Hunter or presumed known to the party. Some of the underlying lore is preliminary and may be revised by Emily or Wiley. Do not surface it in public-facing summaries, session logs, relationship metadata, or in-character play.**
>
> **Origin and hoard:** Kyros was originally an emerald dragon very long ago, capable of taking a humanoid form that he preferred. He initially disliked being a dragon; a former male romantic partner helped him become more comfortable with that part of himself. The partner's identity and fate are unresolved. Kyros hoarded knowledge, including a great library in what is now the Wastes and treasure scattered among caches.
>
> **Equalizer War and the mask:** While seeking shelter in a panic during the Equalizer War, he made a deal with an unidentified entity that collects bodies for its own use. According to the preliminary account, the entity deceived him into surrendering his original body, placed his soul in a mask, and left the mask buried for centuries. The identity of the entity, exact terms, chronology and underlying mechanism are not established beyond this account.
>
> **Current embodiment:** The mask can possess a corpse and animate it with full anatomical control, allowing Kyros to interact with the world in an apparently ordinary manner. His body deteriorates and ultimately requires replacement; this explains the gray appearance and his near-total covering of it. He retains senses through the mask, including sight, hearing and touch. If the mask is removed, the body immediately collapses. He can remain aware in the mask; the only spell reported to be available without a host body is Mage Hand, flavored as a kind of telepathic manipulation. His psychic spell preference is connected to his circumstances. Exact repair or preservation mechanics, discomfort, speech while disembodied and the consequences of a living soul wearing the mask remain unclear. Merely touching it has no additional effect according to Emily, but Kyros reacts with fear for Hunter's safety; do not extrapolate to a mechanically defined curse or saving throw. Hunter's awareness of the intensity of that reaction depends on events actually accepted into continuity; the imagined mask-touch and intervention scenes are not established incidents.
>
> **Objectives and trust:** He is attempting to recover what he lost, with Hunter assisting as protection and a practical traveling guide. Regaining his original body and freeing himself from dependence on replacement bodies are plausible objectives proposed by Mason, not separately confirmed. Emily explained that Kyros chose Hunter because he looked trustworthy, was honest and forthright, and seemed unlikely to cheat him behind his back. Because Kyros struggles to read social cues, a companion willing to tell him plainly when something is wrong is valuable.
>
> **Unconfirmed cross-campaign speculation:** Mason suspects the former partner may have been Anuberath; this is explicitly unconfirmed and is not a relationship entry or revealed fact. Emily has indicated that events in Sands of Desolation may have consequences for Beyond the Veil, but the nature of any connection is unresolved. Do not amend Anuberath's note or Sands of Desolation continuity on this basis. No draconic tells or clues for Hunter to detect are established.
>
> **Sources:** Mason's *Hunter Smith Description and Backstory* (Part 2, revised narrative; assumed canon for the first meeting); *Hunter and Kyros Fic* (Draft 2, possible continuity); Emily's direct clarifications relayed by Mason on Kyros's motivation, mask touching and fear for Hunter; Mason's OOC account of Kyros's preliminary backstory and embodiment; Emily-approved visual reference. These are pre-campaign materials rather than session evidence.
