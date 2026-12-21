---
type: Mystery
date: 12-12-2026
campaign: Sands of Desolation
world: Astodan
status: Partially Answered
summary: 'A younger Xerac was resurrected and defeated in S76; the throne-room lich in S91 was a false magical likeness. How the iterations relate, the original lich’s current whereabouts, their relation to Necropolis experiments and planar convergence remain unresolved.'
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
lastSeen: '[[Lich, Please]]'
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
- **[[Campaigns/Sands of Desolation/Session Journal/Skull and Bones|Skull and Bones]] (Session 76):** Wynn successfully resurrects a battlefield commander after Jonks counters his Speak with Dead attempt; the commander is a younger Xerac. The party later destroys the demilich iteration. The skull speaks favorably of Skeletor and reports his retreat. The party discusses multiple copies; its destruction does not independently establish his final fate or the identity of the lich above. Wiley’s later explanation is recorded separately below.

- **[[Campaigns/Sands of Desolation/Session Journal/All's Well That Ends Well|All's Well That Ends Well]] (Session 80):** The nameless skeletal envoy in the Material Plane identifies Xerac as its master and professes devotion to Skeletor. This is additional evidence of ongoing undead allegiance to Xerac, but does not identify which iteration is involved or prove he directs the merger.


- **[[Campaigns/Sands of Desolation/Session Journal/Daniel's Last Session|Daniel's Last Session]] (Session 83):** Grayson reports former service to the local lich and describes Skeletor as his former master’s master. Charles VII is defeated and partially consumed by Grayson.
- **[[Campaigns/Sands of Desolation/Session Journal/Anyone and Everyone|Anyone and Everyone]]–[[Campaigns/Sands of Desolation/Session Journal/The Scales Tip|The Scales Tip]] (Sessions 84–85 — comparative evidence only):** Grayson describes Xerac’s experiments to improve undead durability and usefulness. An intelligent skeleton resembling Charles VII appears again in a patrol. Its identity and return mechanism remain uncertain. Local Danse Macabre apparatus controls Grayson; a statue of Xerac is found in the shrine. These discoveries concern undead control and possible repeated reanimation, but do not establish the origin of Xerac’s iterations, their relationship to Charles VII, or which iteration currently operates the Necropolis. Through S90 the latest direct testimony concerning Xerac and the alleged hierarchy was S83; the apparatus comparisons do not establish duplication mechanics. S91 adds a direct encounter with a false likeness.

- **[[Campaigns/Sands of Desolation/Session Journal/Lich, Please|Lich, Please]] (Session 91):** Grayson identifies the defeated throne-room lich as a false magical copy intended to delay the party (**Insight 18**). True Xerac’s whereabouts remain unverified. Do not assume this is the younger incarnation destroyed in S76.

> [!warning]- December 15, 2026 — player-only clarification
> Wiley explains that Resurrection effectively created a younger copy retaining knowledge up to an earlier period; the original Xerac remained independently active. The young incarnation returned to its associated phylactery after its defeat. The creation and survival of this particular iteration are therefore explained at player level. The exact soul mechanics, number of phylacteries, their locations, degree of coordination and each incarnation’s objectives remain unresolved, as does the identity of the lich directing planar convergence. Do not assume that the local party or the Shadowfell party knows the OOC explanation. No session-based lastSeen change; this is a post-cutoff clarification, not a new encounter. [[Reconstruction/Sands of Desolation/Production Supplemental Updates/2026-12-15 - Production Supplemental Update|December 15 Production supplemental update]].

> [!warning]- Session 91 supplemental evidence (OOC)
> Wiley discusses two prior iterations, phylactery reformation, and skull-lord/lich hybrid head roles. Which entity the ambiguous descriptions refer to remains uncertain; no new phylactery location or fresh total of extant Xeracs established.
>
> *Source: [[Reconstruction/Sands of Desolation/Live Session Records/Session 91 - Reconstruction Record|Session 91 reconstruction record]].*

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
