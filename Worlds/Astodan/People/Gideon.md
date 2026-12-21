---
type: Creature
subtype: NPC
date: 04-30-2026
world: Astodan
status: Dead
attitude: Hostile
alignment: Unknown
aliases:
- Gideon the Judge
tags: []
summary: Empyrean guardian of the destructive hemisphere; returned to reclaim it alongside the Sovereign; killed in S56.
campaigns:
- Sands of Desolation
statusAsOf: '[[Thornwick Fingered Gideon... TO DEATH!!!]]'
location: '[[Gaia''s Cradle]]'
home: null
origin: null
affiliations: []
relations:
- person: '[[Worlds/Astodan/People/Wonder|Wonder]]'
  type: Individual who named Gideon as her patron and received help restoring her body
  certainty: Wonder’s testimony S27; no class inferred
- person: '[[Worlds/Astodan/People/The Sovereign|The Sovereign]]'
  type: Allied guardian of the complementary hemisphere
  certainty: Observed S52–56; protective purpose explained by Narci S57
portrait: null
---
# Gideon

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

Gideon the Judge was a massive, once-radiant **Empyrean**, a celestial who held the destructive hemisphere embedded in his chest at the [[Tower of Icarus]]. After the party took it, he later reappeared bearing a healed wound and cracks in his chest, and allied with the fiend [[The Sovereign]]. Their forces sought the return of the orb halves they claimed to have safeguarded for millennia. [[Narci]] concludes that both guardians were protecting the world and the orb from the undead. Gideon was killed by [[Thornwick]] at [[Gaia's Cradle]] in [[Thornwick Fingered Gideon... TO DEATH!!!|Session 56]]; unfamiliar ancient magic surrounded his wound. His means of return and the origin of his guardianship remain unknown.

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




- **Session 5 — [[Battle for the Bulge]]:** The party reached Gideon's chamber after encountering two imprisoned [[Radiant Idol|Radiant Idols]] and a [[The Golden Eye of Icarus|golden eye]] visible only to Diane. Gideon condemned the party and fought them, apparently protecting the hemisphere in his chest. The written journal records **AC 22** and **magic resistance**; the missing combat recording cannot independently verify those values. Thornwick's player later confirmed that he succeeded on a Strength check and tore the hemisphere free during the final stretch of this fight.
- **Session 6 — [[A Second Session has Hit the Towers]] (aftermath only):** Recording B09 starts after the fight, with Gideon absent, the hemisphere recovered, and the surrounding land beginning to regenerate. Gideon does **not** reappear in this session. The legacy note marked him Dead; the supplied audio does not independently establish his fate at that historical checkpoint. Session 52 confirms his return.

**Later evidence:** [[The Hemisphere of Gideon]] is Resolved as to the engine’s identity. Why the idols were imprisoned and Gideon’s authority remain unexplained. Diane's [[The Golden Eye of Icarus|golden-eye mystery]] has a separate [[Gideons Golden Eye Theory|player theory]] implicating Gideon, but the link is **unconfirmed**, not established lore.

- **[[Campaigns/Sands of Desolation/Session Journal/Amorphous Dreams|Amorphous Dreams]] (Session 11 — discovery):** Drax identifies the recovered orb half as the destructive component of the ancient Rejuvenation Engine. This does not establish Gideon’s original appointment or his method of surviving its effects.
- **[[Leaving the Battlefield]] (Session 27 — testimony, not physical appearance):** [[Wonder]] names Gideon as her patron and says he helped attempt to restore her body. Gideon does not appear and his **Presumed Dead** status remained unchanged at that checkpoint.


- **[[Lore Galore]] (Session 52):** Appears alive outside the city alongside [[The Sovereign]]. A12 02:04–02:09 confirms his celestial Empyrean identity and persistent chest wound. Earlier presumed death is superseded, not erased.

- **[[Let us Battle!]] (Session 53):** Remains behind the advancing army with [[The Sovereign]], bearing earlier injuries. The attackers demand the return of something they claim to have safeguarded for millennia; the journal identifies them as guardians of the orb halves. Motives and means of return remain unknown.

- **[[Thornwick Fingered Gideon... TO DEATH!!!]] (Session 56):** Emerges from the ground inside [[Gaia's Cradle]] with [[The Sovereign]]. [[Thornwick]] kills him, by an undocumented method. His death is recorded in the original journal.

- **[[The Gay Clicker]] (Session 57):** Body examined; unfamiliar ancient magic surrounds the wound. Narci concludes he and the Sovereign had protected the orb halves from the undead. Exact survival mechanism unknown.


## Additional Details

Narci’s explanation answers the central alliance mystery; the origins of guardianship, survival after earlier defeat and the motives behind the siege remain unresolved. The guardians’ hostility toward the adventurers is distinct from their protective purpose.


> [!warning]- ✧ Out-of-Character Knowledge
> *Player-only information. Record the source of each revelation and do not treat it as party knowledge.*

> [!note]- Legacy alignment (OOC)
> Prior recorded alignment: **Lawful Evil**. Independent confirmation was not located in the in-scope evidence review; current alignment metadata is Unknown. The prior value is retained here for provenance, not established canon.
