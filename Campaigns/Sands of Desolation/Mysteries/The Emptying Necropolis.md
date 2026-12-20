---
type: Mystery
date: 12-10-2026
campaign: Sands of Desolation
world: Astodan
status: 'Partially Answered'
summary: 'Xerac and the Wastes are aligned; Grayson reports a former service hierarchy involving Skeletor and Xerac. Organized undead operations and laboratories are established, but the cause, timing, destination and relationship of the emptying to convergence remain unknown.'
people:
- '[[Diane]]'
- '[[Weary]]'
- '[[Queen Isabel]]'
- '[[Xerac]]'
- '[[Skeletor]]'
- '[[Nameless Tricorn Skeleton]]'
- '[[Phoebe]]'
- '[[Grayson]]'
- '[[Charles VII]]'
organizations: []
places:
- '[[Gilded Lands]]'
- '[[Hallowed Bastion]]'
- '[[The Wastes]]'
firstSeen: '[[Omnomicon Question Session]]'
lastSeen: '[[Experimental Gloryholes]]'
aliases: []
tags: []
---
# [[The Emptying Necropolis]]

> [!fas-infobox|right no-title] Mystery Overview
> ## ✧ Mystery Overview ✧
> **Status:** `INPUT[inlineSelect(option(Unresolved), option(Partially Answered), option(Resolved)):status]`
>
> **First Discovered:** `=this.firstSeen`
>
> **Last Discovery:** `=this.lastSeen`
>
> **Aliases:** `INPUT[inlineList:aliases]`
## The Question

*`=this.summary`*

## What We Know

- **[[Omnomicon Question Session]] (Session 68.5):** The Omnomicon reports that the necropolis in the Gilded Lands is being emptied. It does not explain by whom, why, or where anything removed is going. No independent confirmation or adopted expedition is established.

- **[[What Goes Up, Must Come Down]] (Session 70):** Queen Isabel reports that the dead are spilling forth from the Necropolis. The party identifies it as Hallowed Bastion and recalls Xerac as ruler. The report provides a possible destination for some undead, but the cause, scale and connection to the Omnomicon’s report are not established. The adopted expedition is tracked in [[Defeat the Necropolis]].

- **[[Campaigns/Sands of Desolation/Session Journal/Old Friends, New Allies|Old Friends, New Allies]] (Session 79):** Queen Isabel reports widespread undead, including war and arena casualties and animals. The Griffin Empire and Dwarven Forge help contain the outbreak; undead from the north appear more organized than those from the west. Their command structure, source and relationship to the reported emptying remain unknown. The expedition belongs to [[Defeat the Necropolis]].

- **Established campaign knowledge (player clarification, December 13, 2026):** [[Xerac]] and [[The Wastes]] are aligned. The exact session in which this alignment was established is not yet identified in this review; it is not a new Session 79 discovery.

> [!note]- Working interpretation (player inference)
> The timing of the Necropolis emptying and undead offensive may be intended to help conquer the Material Plane while the planes merge. The known alignment, ongoing [[The Necrotic Spires|planar convergence]] and undead offensive support this possibility. The precise strategy, causal relationship, command structure and reason for the timing are not independently confirmed. The knowledge question remains **Partially Answered**; the operational response remains [[Defeat the Necropolis]] and [[Oppose the Undead in the Material Plane]].

- **[[Campaigns/Sands of Desolation/Session Journal/All's Well That Ends Well|All's Well That Ends Well]] (Session 80):** A skeletal envoy names Xerac as its master, professes devotion to Skeletor and offers conditional passage through the undead-held lands. The exchange provides a lead about overlapping allegiances, not proof of the full command hierarchy or the strategic purpose of the emptying.
- **[[Campaigns/Sands of Desolation/Session Journal/Penny in the Air...|Penny in the Air...]]–[[Campaigns/Sands of Desolation/Session Journal/The Penny Drops|The Penny Drops]] (Sessions 81–82):** Phoebe scouts the sunken Necropolis; the party witnesses violent winds and a funnel of sand above it. They reunite on an overlooking dune. The storm's origin and any connection with the undead outbreak or planar convergence remain unknown. The expedition itself is tracked in [[Defeat the Necropolis]].


- **[[Campaigns/Sands of Desolation/Session Journal/Daniel's Last Session|Daniel's Last Session]] (Session 83):** Grayson describes Skeletor as his former master's master and identifies former service to the local lich. This supports a possible Skeletor–Xerac hierarchy, but is Grayson’s testimony, not independent confirmation of its current structure. Wasabi experiences an apparent planar boundary at the city wall and the group detects pre-existing Forbiddance. The relation to the larger merger is unknown.
- **[[Campaigns/Sands of Desolation/Session Journal/Anyone and Everyone|Anyone and Everyone]]–[[Campaigns/Sands of Desolation/Session Journal/The Scales Tip|The Scales Tip]] (Sessions 84–85):** Grayson describes Xerac’s experiments on Level 4. A Level 2 patrol demands Xerac’s signet and includes unusual infectious undead normally found below; it reports an unspecified threat above subdued. The party finds local undead-control circles and Death Gems holding souls. These establish organized activity within the Necropolis but do not establish the scale, cause, strategic purpose or destination of the reported emptying.

- **[[Dying for Pie]]–[[Mother's Wrath]] (Sessions 87–88):** Grayson recalls that the gladiatorial grounds would normally contain guards, vendors, bookmakers and spectators; the deserted stalls and absence of normal personnel are unusual. Ethereal spectators and an undead priest remain in the arena, and some metal at the forge is still warm. These are further observations of abnormal occupancy, not proof of where the missing undead went or why.

- **[[Krack a Lackin]] (Session 89):** The forge and regenerative infrastructure remain functional; Everyone reports the master is in the dungeon. Phoebe’s deity escapes the aquatic enclosure, flooding the area.
- **[[Experimental Gloryholes]] (Session 90):** The party finds stored corrupted faith, an active security chamber and numbered experiments. Anyone says the experiments are intended to alter life. These demonstrate ongoing infrastructure and local activity, not the destination or strategic reason for the earlier emptying.

## Discoveries

### Sessions Referencing This Mystery
```dataviewjs
const current = dv.current();

// Resolve both ordinary and path-qualified wiki links.
function resolvesTo(value, fromPath, expectedPath) {
    if (!value) return false;
    const raw = value.path ?? String(value)
        .replace(/^!?\[\[/, "")
        .replace(/\]\]$/, "")
        .split("|")[0];

    const dest = app.metadataCache.getFirstLinkpathDest(raw, fromPath);
    return dest?.path === expectedPath ||
           raw === expectedPath ||
           raw === expectedPath.replace(/\.md$/, "");
}

const sessions = dv.pages(`"Campaigns/${current.campaign}/Session Journal"`)
    .where(s =>
        s.type === "Session Journal" &&
        (
            Array.from(s.file.outlinks ?? [])
                .some(link => resolvesTo(link, s.file.path, current.file.path)) ||
            resolvesTo(current.firstSeen, current.file.path, s.file.path) ||
            resolvesTo(current.lastSeen, current.file.path, s.file.path)
        )
    )
    .sort(s => Number(s.sessionNum ?? -1), "asc");

if (sessions.length) {
    dv.table(
        ["Session", "Date", "Journal"],
        sessions.map(s => [
            dv.fileLink(s.file.path, false, `Session ${s.sessionNum}`),
            s.date ?? "Not recorded",
            s.summary ?? "-"
        ])
    );
} else {
    dv.paragraph("*No linked session journals yet.*");
}
```

## Related Quests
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

const quests = dv.pages('"Campaigns"')
    .where(q =>
        q.type === "Quest" &&
        String(q.status ?? "").trim().toLowerCase() !== "undiscovered" &&
        Array.from(q.mysteries ?? [])
            .some(m => matchesLink(m, current))
    )
    .sort(q => q.file.name, "asc");

if (quests.length) {
    dv.table(
        ["Quest", "Campaign", "Status"],
        quests.map(q => [
            q.file.link,
            q.campaign ?? "-",
            q.status ?? "Unknown"
        ])
    );
}
```


## Associated People & Places
```dataviewjs
const current = dv.current();

// The frontmatter fields are the curated associations for this mystery.
// People and Place notes can look these up in reverse via Related Mysteries.
function asArray(value) {
    if (value == null) return [];
    if (Array.isArray(value)) return value;
    if (typeof value.array === "function") return value.array();
    return [value];
}

function linkFor(value) {
    const text = value?.path ?? String(value);
    const match = text.match(/^!?\[\[([^\]|]+)(?:\|([^\]]+))?\]\]$/);
    const target = match ? match[1] : text;
    const alias = value?.display ?? (match ? match[2] : undefined);
    const resolved = app.metadataCache.getFirstLinkpathDest(target, current.file.path);

    return resolved ? dv.fileLink(resolved.path, false, alias || undefined) : value;
}

let hasAssociations = false;

for (const [label, field] of [
    ["People", current.people],
    ["Places", current.places],
    ["Organizations", current.organizations]
]) {
    const entries = asArray(field).filter(Boolean);
    if (!entries.length) continue;

    hasAssociations = true;
    dv.header(3, `${label} (${entries.length})`);
    dv.list(entries.map(linkFor));
}

if (!hasAssociations) {
    dv.paragraph("*No associated people, places, or organizations recorded yet.*");
}
```

## Related Notes

- [[Defeat the Necropolis]] and [[Oppose the Undead in the Material Plane]] — operational objectives, distinct from this question.
- [[Xerac's Iterations]] — reported allegiances do not establish the full hierarchy or purpose of the emptying.

- [[Omnomicon]]

- [[The Necropolis Death Gems]]
- [[The Watchers and the Four Tombs]]
- [[The Necropolis Experiments]]
