---
type: Mystery
date: 12-12-2026
campaign: Sands of Desolation
world: Astodan
status: Unresolved
summary: "Are Karnet and Skeletor the same individual, or what relationship, if any, exists between them?"
people:
- '[[Worlds/Astodan/People/Karnet|Karnet]]'
- '[[Worlds/Astodan/People/Skeletor|Skeletor]]'
organizations:
- '[[Arcana Unleashed]]'
places: []
firstSeen: null
lastSeen: null
aliases: []
tags: []
---
# Karnet and Skeletor's Identity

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

> [!warning]- Player theory — December 11, 2026 (OOC only)
> Mason reports that Emily was trying to tell him about a connection between Karnet and Skeletor while Wiley smiled. Mason strongly suspects Karnet is Skeletor. Wiley’s smile is circumstantial, not verbal confirmation. See [[Campaigns/Sands of Desolation/Player Knowledge & Theories/Karnet Is Skeletor Theory|Karnet Is Skeletor Theory]] for evidence and alternatives.

No in-world discovery date is assigned. Maintain separate identities until supported by later evidence. Karnet’s historical membership in Arcana Unleashed does not establish Skeletor’s membership, identity or history; no merged biography or alias is warranted.

## Discoveries

> [!warning]- Session 91.5 — five-name discrepancy (restricted)
> [[Worlds/Astodan/People/Zayn Elrash|Zayn]] names four people in common with the historical [[Worlds/Astodan/Organizations/Arcana Unleashed|Arcana Unleashed]] roster; the unmatched names are [[Worlds/Astodan/People/Skeletor|Skeletor]] and [[Worlds/Astodan/People/Karnet|Karnet]] respectively. The mismatch increases circumstantial support for [[Campaigns/Sands of Desolation/Player Knowledge & Theories/Karnet Is Skeletor Theory|Karnet Is Skeletor Theory]]; it is not explicit identity confirmation or proof the two rosters describe the same group. No in-character identity discovery, alias or status change.
>
> *Sources: [[Campaigns/Sands of Desolation/Session Journal/The Weight of a Mantle|The Weight of a Mantle (Session 91.5)]].*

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

- [[Campaigns/Sands of Desolation/Player Knowledge & Theories/Karnet Is Skeletor Theory|Karnet Is Skeletor Theory]]
- [[Campaigns/Sands of Desolation/Mysteries/The Longevity of Arcana Unleashed|The Longevity of Arcana Unleashed]]
