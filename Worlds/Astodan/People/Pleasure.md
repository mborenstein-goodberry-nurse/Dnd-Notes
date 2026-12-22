---
type: Creature
subtype: NPC
date: 04-23-2026
world: Astodan
status: Alive
attitude: Hostile
summary: Influential rose-masked figure from the Gilded Lands; reported leader of the Guild of Legends, hostile toward the party.
alignment: Unknown
aliases:
- Rose
- Rose Lady
- Rose (Masked Woman)
tags: []
campaigns:
- Sands of Desolation
statusAsOf: '[[Campaigns/Sands of Desolation/Session Journal/A Deal Broken|A Deal Broken]]'
location: '[[Worlds/Astodan/Places/New Phyrexia]]'
home: null
origin: null
affiliations:
- organization: '[[Worlds/Astodan/Organizations/Hydra''s Heart|Hydra''s Heart]]'
  role: Reported historical governing figure
  status: Unknown
  certainty: Original world overview p. 42; current office unknown
- organization: '[[Worlds/Astodan/Organizations/Guild of Legends|Guild of Legends]]'
  role: Reported leader
  status: Unknown
  certainty: DM identified role S16; current standing unknown
relations:
- person: '[[Worlds/Astodan/People/Duke Ingrail|Duke Ingrail]]'
  type: Subordinate who visibly deferred to her authority
  certainty: Observed S3; precise office unknown
- person: '[[Worlds/Astodan/People/Graves Hellborne|Graves Hellborne]]'
  type: Previous business associate
  certainty: Graves’s statement and S16 visit
- person: '[[Worlds/Astodan/People/Biara|Biara]]'
  type: Reported recipient of manticores she supplied
  certainty: Queen Isabel’s testimony S70
portrait: null
---
# Pleasure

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
At the Session 3 reception at [[Ingrail's Estate]], Diane encountered an influential woman in elegant rose-colored clothing and a pale pink-white **porcelain masquerade mask** with painted red lips. Her face was largely obscured. A metal claw-like nail ornament cut [[Diane]]'s chin when she seized it. Diane described the stranger as **Rose**, a nickname, rather than an introduced name. In a later **private** Session 11 conversation, [[Thrax]] identified this woman as **Pleasure**.

In [[Campaigns/Sands of Desolation/Session Journal/A Deal Broken|A Deal Broken]], the DM identified Pleasure as **leader of the [[Guild of Legends]]**. She was physically seen at [[Worlds/Astodan/Places/New Phyrexia]] heading to meet Graves. Her goals, and the Guild’s relationship (if any) to Graves’s five listed guilds, remain unestablished.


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

- **Session 1:** The party found a letter connected with the Brutus Squad ambush, signed **Pleasure**. At that point they knew the name was tied to leadership in the Gilded Lands but had not met the signer.
- **[[Happy Hunger Games!|Session 3]] — known then as Rose:** She summoned Diane during the reception at [[Ingrail's Estate]]. [[Duke Ingrail]] visibly deferred to her, appearing afraid to contradict her. She knew about [[Weary]]'s damaged soul and the party's encounter with her agents, including their killing of a basilisk. She offered the party unobstructed passage toward the [[Tower of Icarus]] **only if they survived the Blood Games**; she did not offer an escort. She threatened Diane and cut her chin with a metal nail ornament. At the time, Diane **did not know** this woman's identity as Pleasure; the early source explicitly posed it as a question.



- **[[Amorphous Dreams|Session 11]]:** [[Diane]] experienced another nightmare involving the rose-masked woman. In a subsequent **private** conversation, [[Thrax]] identified this woman to Diane by the name **Pleasure**. This resolves the identity question for Diane but does not establish Pleasure's motives or make Diane's private discovery party-wide knowledge. See [[Identity of the Rose-Masked Woman]] for the historical identity mystery.

- **[[Campaigns/Sands of Desolation/Session Journal/A Deal Broken|A Deal Broken]] — New Phyrexia:** Pleasure, in pink armor, came to meet [[Worlds/Astodan/People/Graves Hellborne]]; Graves indicated they had previous business dealings. **Pleasure personally slipped a note into Diane’s pocket** during the brief encounter (player confirmation). The note invoked [[Sun Home]] and was readable by Diane but appeared blank to Noisy Owlbear. Pleasure’s act of **delivery is confirmed**; its author and magical mechanism have not been identified. The DM characterized Pleasure as leader of the **Guild of Legends**. This guild is **not established** as one of the five guilds operating under the Pirate King.

- **[[Campaigns/Sands of Desolation/Session Journal/What Goes Up, Must Come Down|What Goes Up, Must Come Down]] (Session 70 — report only):** Queen Isabel reports Rose was present and supplied Biara with manticores. This is not a later direct appearance or independent proof of the full nature of their arrangement.

## Additional Details

The original world overview (p. 42) lists Pleasure among the five Gilded Lands governing figures collectively known as [[Hydra's Heart]]. Session 16 separately identifies her as leader of the [[Guild of Legends]]. These are attributed historical roles; their relationship and her current offices are unknown. Neither organization is established as one of the Pirate King’s five guilds.
- **Historical alias:** “Rose” / “Rose Lady” reflects Diane’s Session 3 descriptive nickname. In early-session journals, link as `[[Pleasure|Rose]]` (or `[[Pleasure|the rose-masked woman]]`) to **retain the name the party used at the time**.
- **Historical identity note:** The separate `Rose (Masked Woman).md` note has been merged into this one. No second individual is implied.
- **Sources:** Original Session 3 recording (B03), original Google Docs (Session 3 and Rose Lady entry), and Session 11 private Thrax conversation (B17). Identity first confirmed **to Diane**, not necessarily the rest of the party.


> [!warning]- ✧ Out-of-Character Knowledge
> *Player-only information. Record the source of each revelation and do not treat it as party knowledge.*

> [!warning]- Private supplemental evidence — Diane
> Emily’s Discord response dated October 5, 2025 records Diane’s **Insight check of 20** regarding Rose’s remarks about sins and helping her friends. Diane believed Rose referred to losing her companions to slavery under Ingrail, but sensed an undertone that made her question whether Rose was digging into something deeper. This is Diane’s private impression, not proof Rose knew her earlier history. The source date is not necessarily the original encounter date.

> [!note]- Legacy alignment (OOC)
> Prior recorded alignment: **Unaligned**. Independent confirmation was not located in the in-scope evidence review; current alignment metadata is Unknown. The prior value is retained here for provenance, not established canon.
