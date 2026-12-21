---
type: Creature
subtype: NPC
date: 12-03-2026
world: Astodan
campaigns:
- Sands of Desolation
status: Unknown
statusAsOf: '[[Campaigns/Sands of Desolation/Session Journal/Hit the Ground Running|Hit the Ground Running]]'
attitude: Helpful
location: '[[Worlds/Astodan/Places/Crownsburrow|Crownsburrow]]'
home: null
origin: null
affiliations: []
relations:
- person: '[[Campaigns/Sands of Desolation/The Party/Thornwick|Thornwick]]'
  type: Leader and companion
  certainty: Confirmed (December 4–5 clarification)
aliases: []
summary: Gnome sidekick to Thornwick; soul exchanged to bring Ozzy back. His comatose body was last seen in the party cart at Crownsburrow; ultimate fate unknown.
portrait: null
tags: []
---
# Gork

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

Personal assistant to [[Campaigns/Sands of Desolation/The Party/Thornwick|Thornwick]], as identified in the handwritten notes when Thornwick and Arthur rejoin the party in Sirvanna. A gnome recruited during Thornwick and Damien’s separate expedition through the Wastes. He served as a guide with knowledge of the region, comparable to Noisy Owlbear’s role. The precise circumstances of recruitment are disputed. See [[Reconstruction/Sands of Desolation/Batch Records/Batch 12 - Reconstruction Record#Source 11|Wastes expedition]].

In Helm, Gork’s soul is exchanged to facilitate [[Campaigns/Sands of Desolation/The Party/Ozzy|Ozzy]]’s return. [[Campaigns/Sands of Desolation/The Party/Thornwick|Thornwick]] reacts with grief and anger. The recipient of the soul and precise transaction were unknown at this historical checkpoint; see the restricted S91 soul-location disclosure below. In [[Campaigns/Sands of Desolation/Session Journal/Hit the Ground Running|Hit the Ground Running]] (Session 68), his body is present in the Material Plane party’s cart at [[Worlds/Astodan/Places/Crownsburrow|Crownsburrow]]. It is described as marionette-like and comatose; the table recalls that it has been healed when injured. No return of his soul or recovery of consciousness is confirmed.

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

- **[[Campaigns/Sands of Desolation/Session Journal/Duality of Mason|Duality of Mason]] (Session 37):** Introduced as Thornwick’s personal assistant during the party’s reunion, following the delivery of the alloy to the Mechanical Wonders workshop.

- **[[Campaigns/Sands of Desolation/Session Journal/We Forget Consent|We Forget Consent]] (Session 43):** Develops madness described as permanent, believing others judge him constantly. Persistence is unverified.

- **[[Campaigns/Sands of Desolation/Session Journal/Zach Dies Again|Zach Dies Again]] (Session 47):** His soul is exchanged to bring [[Campaigns/Sands of Desolation/The Party/Ozzy|Ozzy]] back after she draws Void from the [[Campaigns/Sands of Desolation/Other/Deck of Many Things|Deck of Many Things]]. Thornwick damages the party cart in distress; Damien and Soren redirect him. Gork’s fate remains unresolved.


- **[[Campaigns/Sands of Desolation/Session Journal/Code Names for Gay Sex|Code Names for Gay Sex]] (Session 50):** His body survives the cart fire but is burned; no evidence that his soul has returned.
- **[[Campaigns/Sands of Desolation/Session Journal/Lore Galore|Lore Galore]] (Session 52):** Burn cream is applied to his body before the expedition to Gaia’s Cradle. Final effects and soul status remain unknown. Location reflects transport of the body, not evidence that he is alive or conscious.

- **[[Campaigns/Sands of Desolation/Session Journal/Hit the Ground Running|Hit the Ground Running]] (Session 68):** A Vindicator inspects Gork’s body in the cart at [[Worlds/Astodan/Places/Crownsburrow|Crownsburrow]]. The party describes him as extremely ill and seeks someone who can heal him. [[Jimminey]] imitates his voice telepathically; this is not Gork speaking. Last directly observed location updated; the exact subsequent disposition of the body is not recorded.

## Additional Details

### Mechanical continuity (OOC)

- **Historical sidekick:** gnome assistant/guide, no verified class, level, statblock or progression. S43 madness described as permanent at the time; persistence unknown.
- S47 soul exchanged to return Ozzy after Void draw; body remains comatose/marionette-like, survives S50 fire and is treated S52. S68 body present in cart; healing injured flesh does not establish restored consciousness or soul. See restricted recovery testimony below; mechanism and permanent impossibility remain uncertain.
- No new status or disposition assigned here. Later Session 91 Production developments explicitly held for integration.

> [!warning]- ✧ Out-of-Character Knowledge
> The player recalls that [[Campaigns/Sands of Desolation/The Party/Ozzy|Ozzy]] later became particularly attached to Gork. Vanessa clarifies that the attachment was partly Ozzy teasing Thornwick. The soul exchange is now anchored to Session 47 by Emily’s contemporary recap. Mason recalls proposing resurrection and being told it would not work; timing, reason and whether recovery is permanently impossible remain unconfirmed. Warrick was not involved in the recruitment account. The Session 68 cart encounter is now integrated; subsequent disposition remains unknown. The exchange does not establish consent or his attitude toward Ozzy.

> [!warning]- Session 91 — location of Gork’s soul (OOC)
> Wiley states that Gork remains in a soul stone at the former casino site, [[Worlds/Astodan/Places/The Demon Royale|The Demon Royale]], guarded by a lieutenant of Hell whose precise name is unclear. Grayson indicates he previously could not take the stone due to the guardian. The lieutenant maintains the portal but is not itself the portal. The unresponsive body is a separate entity/location; no restoration or death established. Preserve last confirmed body location and Unknown status.
>
> *Source: [[Reconstruction/Sands of Desolation/Live Session Records/Session 91 - Reconstruction Record|Session 91 reconstruction record]].*
