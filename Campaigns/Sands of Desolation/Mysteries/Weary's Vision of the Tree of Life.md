---
type: Mystery
date: 12-08-2026
campaign: Sands of Desolation
world: Astodan
status: "Resolved"
summary: "What did Weary's Wild Magic vision represent? The Session 57 crisis echoed elements of the vision but differed in outcome; its immediate significance is resolved, not the underlying surge mechanics."
people:
- '[[Weary]]'
- '[[Bastion]]'
- '[[Worlds/Astodan/People/Bane|Bane]]'
organizations: []
places:
- '[[Tree of Life]]'
- '[[The Bauble]]'
firstSeen: '[[The Battle Rages On]]'
lastSeen: '[[The Gay Clicker]]'
aliases: []
tags: []
---
# Weary's Vision of the Tree of Life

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


- [[The Battle Rages On]]: A Wild Magic surge presents a vision described as a glimpse of the future: Bastion falls, bodies lie scattered, Bane stands before the great tree, and necrotic energy pours from a rift in it. The surge classification (good, bad or natural) is unknown. No event depicted is confirmed to have happened or to be inevitable.
- Bane’s presence does not establish responsibility or a change in allegiance.

- **[[The Gay Clicker]]:** Bane attacks Bastion and the orb is stolen amid necrotic magic at the Tree of Life. Bastion and Narci survive, unlike the feared outcome. Weary’s player interprets the vision as a near-term possible future if the party failed; elements occurred but the actual outcome differed. The corresponding crisis concluded in Session 57, providing a natural endpoint for this immediate vision question. **Resolved** for purposes of the current review; this does not establish prophecy, a counterfactual timeline, the precise nature of the surge or a guaranteed deadline for every vision. Reopen only if meaningful later evidence warrants it.

> [!warning]- OOC interpretation and review boundary
> In the Stage 7 review, Weary’s player recalled another future vision involving him and Diane facing a two-headed dragon with the town and party devastated, whose feared outcome did not occur. He interprets these as near-term visions, not necessarily inevitable or indefinitely outstanding predictions. This is owner recollection and interpretation, not a DM-confirmed surge mechanic; the other vision's exact discovery and resolution dates are not added here. No unrevealed Wild Magic table entries consulted. See [[Review Standards and Scope]] for the provisional event-based closure standard; revisit the general convention during v3 if desired.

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

- [[Wild Magic - Revised]]
