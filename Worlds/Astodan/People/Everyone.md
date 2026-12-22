---
type: Creature
subtype: NPC
date: 12-14-2026
world: Astodan
campaigns:
- Sands of Desolation
status: Unknown
statusAsOf: '[[Lich, Please]]'
attitude: Hostile
location: '[[Hallowed Bastion]]'
home: null
origin: null
affiliations: []
relations:
- person: '[[Anyone]]'
  type: Fellow watcher
  certainty: Observed
aliases: []
summary: 'Necropolis watcher; with its fellow watcher siphons healing to sustain the false lich in S91. Extinguishes after its defeat; ultimate fate unknown.'
portrait: null
tags: []
---
# Everyone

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

A medium-sized luminous orb resembling an unusually large will-o’-wisp. It repeatedly asks visitors their identities, communicates with [[Anyone]], understands Undercommon, and describes its role as watching. Both watchers possess unusually substantial life force; triple-digit HP confirmed, exact totals unknown. Their appearance resembles modified will-o’-wisps rather than ordinary grave guides, but Everyone's precise creature type and origin remain unconfirmed.

Everyone guides the forge expedition, promises information about regenerative material, and reports that the master knows the infusion process and is present in the dungeon. Anyone’s composite-origin claim does not independently establish that Everyone was created by the same mechanism. There is no confirmed formal rank or independently established full allegiance. In S91 the pair siphons healing to sustain the false lich; both extinguish after its defeat.

> [!note]- Private knowledge — Diane and Grayson, S84
> Diane’s Perception check of 34 reveals Everyone glowing faint blue when she heals others. She privately tells Grayson. It does not establish transfer of healing or a relationship to Wonder’s former luminous state.

> [!note]- Private observation — Veldrin, S90
> Touching Everyone with his little finger reveals tiny bite marks and missing flesh, **3 piercing damage** and additional damage of unconfirmed type/value. To Veldrin alone, its shimmering appearance fades to reveal numerous tiny teeth. His **Constitution save of 26** resists the poison associated with tasting the oily residue. Other companions’ perceptions and whether the injury was intentional remain unknown.

> [!note]- OOC — Healing observations (Session 90)
> Mason confirms that Wiley has been counting the HP Diane heals while Everyone observes. In Session 90 the DM explicitly asks for Diane's healing amount, corrected to **74 HP**. The table connects the question to earlier healing observations; the cumulative total, whether Everyone receives any healing, and the purpose of the tracking were not established at that checkpoint. S91 establishes the pair’s siphoning and transfer of 292 HP of healing to the false lich, not a personal HP total for either watcher.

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

- **[[Anyone and Everyone]] (Session 84):** Repeatedly asks identities, accompanies the party through pristine corridors, communicates with Anyone by relaying names and indicates the visitors were expected. Grayson recalls their names but did not witness creation or experimentation upon them. Private healing observation preserved above.
- **[[The Scales Tip]] (Session 85):** Greets Phoebe and Veldrin beyond the bridge and indicates the stairs.
- **[[Part of the Ship, Part of the Crew]] (Session 86):** Guides the forge-bound party to the pasture and explains the containment metal came from the forge, without identifying its maker.
- **[[Dying for Pie]] (Session 87):** Crosses the underground lake, guides Qhira and alerts her that her companions are fighting for their lives; offers her the choice of continuing or returning. Promises explanation of regenerative material.
- **[[Mother's Wrath]] (Session 88):** Present during Leshy’s rescue.
- **[[Krack a Lackin]] (Session 89):** Both watchers discuss the return of the dead. Grayson identifies them as resembling modified wisps; Everyone reports the master knows the infusion process and is present in the dungeon. That is attributed testimony, not a direct Xerac sighting. Moves away in flooding, then reappears at Level 4 stairs.
- **[[Experimental Gloryholes]] (Session 90):** Accompanies the party into Level 4. Veldrin's private discovery is preserved above.

- **[[Campaigns/Sands of Desolation/Session Journal/Lich, Please|Lich, Please]] (Session 91):** Describes an early flesh-and-metal experiment as a failed test that established possibility and denies being a guide. Participates with the other watcher in collecting healing energy and replenishing the false lich. Together the watchers amass **292 HP** of healing (not either watcher’s own HP). Both extinguish after its defeat; whether destroyed, released or otherwise departed remains unknown. Their last demonstrated actions were hostile; retain historical earlier attitudes in the record.

## Additional Details

*Source: A45–49, approved journals and player review; [[Batch 25 - Reconstruction Record]].*

**Status and attitude:** Unknown reflects both the uncertain creature classification and ultimate fate after S91. Anyone’s greater-undead identification cannot automatically be extended to Everyone. The historical Mixed attitude reflected earlier assistance and Veldrin’s injury; S91 establishes hostile actions. Extinguishing is not proof of permanent death or release. The master’s reported presence does not change Xerac’s direct encounter checkpoint. [[The Watchers and the Four Tombs]] remains Partially Answered.
