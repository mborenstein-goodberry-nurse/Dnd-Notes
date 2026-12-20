---
type: Mystery
date: 12-12-2026
campaign: Sands of Desolation
world: Astodan
status: Partially Answered
summary: How do Xerac’s multiple iterations exist, what does destroying one accomplish, and is he the lich directing
  planar convergence? Grayson reports former service, and the Necropolis contains undead experimentation and control
  systems; no link to the creation of Xerac’s iterations is proven.
people:
- '[[Worlds/Astodan/People/Xerac|Xerac]]'
- '[[Worlds/Astodan/People/Skeletor|Skeletor]]'
- '[[Worlds/Astodan/People/The Fox|The Fox]]'
- '[[Nameless Tricorn Skeleton]]'
- '[[Grayson]]'
- '[[Charles VII]]'
organizations: []
places:
- '[[Gilded Lands]]'
- '[[Hallowed Bastion]]'
firstSeen: '[[Campaigns/Sands of Desolation/Session Journal/Skull and Bones|Skull and Bones]]'
lastSeen: "[[Campaigns/Sands of Desolation/Session Journal/Daniel's Last Session|Daniel's Last Session]]"
aliases: []
tags: []
---
# Xerac's Iterations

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

- **[[Campaigns/Sands of Desolation/Session Journal/Back from the Break!|Back from the Break!]] (Session 75):** The Fox claims an unnamed lich above the Shadowfell directs the merger. This is context, not identification of Xerac.
- **[[Campaigns/Sands of Desolation/Session Journal/Skull and Bones|Skull and Bones]] (Session 76):** The party destroys a demilich identified at the table as an iteration of Xerac and discusses multiple copies. The skull speaks favorably of Skeletor and reports his retreat. Its destruction does not establish Xerac’s permanent death, the nature of the copies, the role of a phylactery, or the identity of the lich above. Mason tentatively corroborates the demilich identification; he arrived late.

- **[[Campaigns/Sands of Desolation/Session Journal/All's Well That Ends Well|All's Well That Ends Well]] (Session 80):** The nameless skeletal envoy in the Material Plane identifies Xerac as its master and professes devotion to Skeletor. This is additional evidence of ongoing undead allegiance to Xerac, but does not identify which iteration is involved or prove he directs the merger.


- **[[Campaigns/Sands of Desolation/Session Journal/Daniel's Last Session|Daniel's Last Session]] (Session 83):** Grayson reports former service to the local lich and describes Skeletor as his former master’s master. Charles VII is defeated and partially consumed by Grayson.
- **[[Campaigns/Sands of Desolation/Session Journal/Anyone and Everyone|Anyone and Everyone]]–[[Campaigns/Sands of Desolation/Session Journal/The Scales Tip|The Scales Tip]] (Sessions 84–85 — comparative evidence only):** Grayson describes Xerac’s experiments to improve undead durability and usefulness. An intelligent skeleton resembling Charles VII appears again in a patrol. Its identity and return mechanism remain uncertain. Local Danse Macabre apparatus controls Grayson; a statue of Xerac is found in the shrine. These discoveries concern undead control and possible repeated reanimation, but do not establish the origin of Xerac’s iterations, their relationship to Charles VII, or which iteration currently operates the Necropolis. The latest direct testimony concerning Xerac and the alleged hierarchy is S83, not the later apparatus comparisons.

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

- [[The Fox's Rise to Power]]
- [[The Necrotic Spires]]

- [[The Necropolis Death Gems]]
