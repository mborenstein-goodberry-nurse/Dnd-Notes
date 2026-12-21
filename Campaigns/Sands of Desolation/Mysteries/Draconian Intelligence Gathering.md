---
type: Mystery
date: 12-07-2026
campaign: Sands of Desolation
world: Astodan
status: Unresolved
summary: Who hired the Dragonborn to collect information about Templar positions,
  and why is the silver Dragonborn wanted?
people:
- '[[Worlds/Astodan/People/Windell|Windell]]'
- '[[Campaigns/Sands of Desolation/The Party/Jonks|Jonks]]'
organizations: []
places:
- '[[Worlds/Astodan/Places/Yomen''s Rest|Yomen''s Rest]]'
- '[[Worlds/Astodan/Places/Templars of Fate|Templars of Fate]]'
- '[[Worlds/Astodan/Places/Heralds of Draconia|Heralds of Draconia]]'
firstSeen: '[[Campaigns/Sands of Desolation/Session Journal/The Whole Burrito|The
  Whole Burrito]]'
lastSeen: '[[Campaigns/Sands of Desolation/Session Journal/The Whole Burrito|The Whole
  Burrito]]'
aliases: []
tags: []
---

# Draconian Intelligence Gathering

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

- [[Campaigns/Sands of Desolation/Session Journal/The Whole Burrito|The Whole Burrito]]: Jonks overhears Windell, the blue Dragonborn, and her unnamed silver Dragonborn companion. The silver Dragonborn is recording information about Templar positions. The silver Dragonborn is wanted; they came from the Grand Bridge and are being paid 20 platinum.
- Employer, purpose and allegiance remain unconfirmed, including any official affiliation with the Heralds of Draconia.

> [!warning]- Reconstruction provenance (OOC)
> Do not equate this with a confirmed state-sponsored espionage operation.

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

- [[Worlds/Astodan/People/Windell|Windell]]
- [[Campaigns/Sands of Desolation/The Party/Jonks|Jonks]]
- [[Worlds/Astodan/Places/Yomen's Rest|Yomen's Rest]]
- [[Worlds/Astodan/Places/Templars of Fate|Templars of Fate]]
- [[Worlds/Astodan/Places/Heralds of Draconia|Heralds of Draconia]]
