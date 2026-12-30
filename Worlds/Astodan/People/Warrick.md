---
type: Creature
subtype: NPC
date: 11-05-2026
world: Astodan
campaigns:
- Sands of Desolation
status: Alive
statusAsOf: '[[The Gay Clicker]]'
attitude: Friendly
location: '[[Foo Fighters|Foo Fighters]]'
home: '[[Tangambalanga]]'
origin: '[[Tangambalanga]]'
affiliations: []
relations:
- person: '[[Weary]]'
  type: Older brother
  certainty: Confirmed
- person: '[[Wonder]]'
  type: Wife
  certainty: Confirmed
- person: '[[Ernon Quest]]'
  type: Father
  certainty: Confirmed
- person: '[[Divari Quest]]'
  type: Mother
  certainty: Confirmed
- person: '[[Campaigns/Sands of Desolation/The Party/Diane|Diane]]'
  type: Sister-in-law
  certainty: Confirmed
- person: '[[Worlds/Astodan/People/Narci|Narci]]'
  type: Mentor; predecessor as Chosen of Vigor (OOC)
  certainty: Mentorship and S57 intention established; succession DM-confirmed Dec 24 (OOC)
- person: '[[Worlds/Astodan/People/Havoc|Havoc]]'
  type: Entity that reportedly spoke through his sword
  certainty: Warrick’s S19 testimony; reported loss
- person: '[[Worlds/Astodan/People/The Sovereign|The Sovereign]]'
  type: Historical patron; deception reported by Narci
  certainty: Owner confirms patron; S28 connection and S57 letter corroborate; exact ritual source unknown
- person: '[[Worlds/Astodan/People/Vigor|Vigor]]'
  type: Current Chosen (OOC)
  certainty: DM confirmed December 24; date and method of succession unknown
aliases: []
summary: 'Weary’s younger brother, repentant warlock and current Chosen of Vigor (DM-confirmed OOC December 24).'
portrait: null
tags: []
---
# Warrick

> [!fas-infobox|right] ✧ NPC Overview
> ```dataviewjs
> const portrait = dv.current().portrait;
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
> *`=this.summary`*
>
> **Status:** `INPUT[inlineSelect(option(Unknown), option(Alive), option(Undead), option(Dead), option(Missing), option(Presumed Dead)):status]`
>
> **Status As Of:** `=this.statusAsOf`
>
> **Attitude**: `INPUT[inlineSelect(option(Unknown), option(Helpful), option(Friendly), option(Indifferent), option(Mixed), option(Unhelpful), option(Hostile)):attitude]`
>
> **Last Known Location:** `=this.location`
>
> **Aliases:** `INPUT[inlineList:aliases]`

## Description

A blue tiefling warlock and the younger brother of [[Weary]], raised in a metalworking family in [[Tangambalanga]]. Their troubled relationship culminated in a Wild Magic accident that scarred Warrick and broke a horn; an older description records no visible injuries, but their healing or disappearance is not established. He claims a deceptive fiendish bargain led him to raise the [[The Necrotic Spires|Necrotic Spires]] unintentionally. Now repentant, he has found some reconciliation with his brother, reunited with his wife [[Wonder]], and regards [[Narci]] as his master. She intended him to inherit her mantle; Wiley confirms that he now holds the title of Chosen of Vigor (OOC). The transfer circumstances and fate of his fiendish pact remain unknown.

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


## Related Quests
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

    // Check whether this NPC is the quest giver.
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


In the first Astodan-series campaign, Warrick was revealed in [[Resurgence|the Resurgence]]'s ritual chamber as the antagonist behind an attempted summoning of a demon army. His wife [[Wonder]] traveled with the adventurers before revealing her complicity. Rather than summoning a demon army, the ritual created towering necrotic spires across the world.

These events precede Sands of Desolation and are known from the player's retrospective account (2026-11-05), supplemented by an undated original person-of-interest entry (Google Docs, p. 38). The failed ritual’s result is established; the fiend’s intent and Warrick’s account of deception remain testimony.

- **[[Travel & Lore for Weary]] (Session 19):** Reunited with [[Weary]] and [[Diane]] at the approach to [[Narci]]'s grove. Warrick **claimed** a fiend promised him a gateway to Hell but gave him a different ritual, resulting in the necrotic spires. He said [[Wonder]] and Weary's parents were missing, and that he had lost [[Havoc's Sword]] after hearing it speak to him. Weary offered help if Warrick could escape his pact; no pact was broken on record. **DM retrospective follow-up (November 2026):** Wiley also recalled the company expecting another fight but being surprised by a Warrick who had found “inner peace”; Wiley said Warrick briefly fought them to verify they were flesh and blood. The exact placement of this test within Session 19 is not confirmed, and it should **not** be used to backfill the undocumented Session 18.
- **[[Into the Fiery Butthole]] (Session 20):** Accompanied the party toward the Caldera tunnel, then **remained with the cart** while the adventurers entered. He did not travel through the tunnel in the documented account.
- **[[Leaving the Battlefield]] (Session 27):** Reunited with his wife [[Wonder]] after the party escaped the Caldera. She had regained her body in the Sovereign's chamber. The details of their reunion are not recorded.

- **[[The Gay Clicker]] (Session 57):** Ozzy finds Narci’s letter expressing intent to pass her mantle to him. He considers Narci his master and believes he can take responsibilities while remaining with Wonder. Transfer not established.

- **[[Collin Fucks Me In-Game]] (Session 62):** Weary tells their parents that Warrick has changed with Narci’s guidance and asks them to trust him. The parents say fear of Warrick drove them into hiding; this is their account, not proof of his intentions. Warrick is not present.

> [!warning]- December 29 — competing ritual source hypothesis (restricted)
> [[Worlds/Astodan/People/Wonder|Wonder]]’s S27 account suggests wider Resurgence activity. Original p. 40 associates [[Worlds/Astodan/People/Sylas|Sylas]] with [[Worlds/Astodan/Places/Resurgence|Resurgence]], a potential ritual intermediary but not established patron/conspirator. [[Worlds/Astodan/People/The Sovereign|The Sovereign]] remains historical patron and strongest named deception lead; [[Worlds/Astodan/People/Great Prophet Saladin|Great Prophet Saladin]]’s involvement unknown. See [[Campaigns/Sands of Desolation/Player Knowledge & Theories/Warrick’s Ritual and the Sovereign Theory|Warrick’s Ritual and the Sovereign Theory]].
>
> Source: [[Reconstruction/Sands of Desolation/Production Supplemental Updates/2026-12-29 - Lore and Theory Evidence Supplement|December 29 evidence supplement]].

## Additional Details


> [!warning]- ✧ Out-of-Character Knowledge
> *Player-only information. Record the source of each revelation and do not treat it as party knowledge.*
**Evidence qualification:** Warrick's account of being deceived, the ritual's purpose and his loss of the sword are his testimony; the nature of the fiendish pact is not independently verified.

> [!warning]- Private character knowledge — Weary and Graves
> **[[A Nice Chat with the Pirate King]] — Later testimony about the earlier ritual:** During Weary’s private conversation with [[Graves Hellborne]], Graves described a warlock using an **uncorrupted living soul** to raise the Necrotic Spires and asserted that the spell could no longer be reversed. **Weary had personally witnessed Warrick perform the earlier ritual**; he deliberately concealed that knowledge from Graves. The soul’s identity is unknown, and Graves’s claimed mechanism and irreversibility remain testimony rather than verified facts.

> [!warning]- Session 91 — ritual and succession clarification (OOC)
> Wiley confirms Warrick’s spell going wrong enabled the necrotic spires to be raised; the raising required a portal and a mortal component the unnamed undead actor could not provide; the exact mortal casting/sacrifice requirement remains ambiguous. This does not establish the sacrificial soul, exact caster requirements, original design or reversibility. Emily’s Vigor succession explanation adds context to Narci’s intent to train Warrick, not confirmation of his appointment.
>
> *Source: [[Reconstruction/Sands of Desolation/Live Session Records/Session 91 - Reconstruction Record|Session 91 reconstruction record]].*

> [!warning]- December 24–27 supplemental (OOC and recovered dialogue)
> Wiley directly confirms Warrick now holds the Chosen of Vigor title and Narci is dead. No duel, precise timeline, powers, appointment procedure or in-character discovery established. Mason confirms Warrick’s former patron was the Sovereign and Wonder’s was Gideon. In S28, asked whether he still feels his former connection to the Sovereign, Warrick replies, “No, I don’t know. It feels different.” In S57 Ozzy finds Narci’s letter explicitly referring to her helping him through “the deception of the Sovereign”. This supports deception, **not identification of the ritual’s supplier or intent**. Compare [[Raising of the Necrotic Spires]] and [[Warrick’s Ritual and the Sovereign Theory]]. [[Reconstruction/Sands of Desolation/Sources/DM & Player Clarifications/2026-12-27 - Post-Review Owner Relay|December 27 owner-relayed clarifications]].
