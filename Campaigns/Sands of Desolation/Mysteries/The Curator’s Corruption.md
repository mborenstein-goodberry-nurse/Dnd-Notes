---
type: Mystery
date: 11-27-2026
campaign: Sands of Desolation
world: Astodan
status: Resolved
summary: The Curator’s apparent corruption was a staged part of the Infinite Mausoleum’s test, not genuine corruption.
people:
- '[[Worlds/Astodan/People/The Curator|The Curator]]'
- '[[Campaigns/Sands of Desolation/The Party/Mirage|Mirage]]'
organizations: []
places:
- '[[Worlds/Astodan/Places/Infinite Mausoleum|Infinite Mausoleum]]'
firstSeen: '[[Campaigns/Sands of Desolation/Session Journal/A Rest Before Battle|A Rest Before Battle]]'
lastSeen: "[[Campaigns/Sands of Desolation/Session Journal/The Mausoleum’s Final Test|The Mausoleum’s Final Test]]"
aliases: []
tags: []
---

# The Curator’s Corruption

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

- [[Campaigns/Sands of Desolation/Session Journal/A Rest Before Battle|A Rest Before Battle]]: Owlbear suspects corruption or malfunction. Mirage’s Mending reduces the apparent corruption; after reboot, the Curator senses only himself. The core remains unsecured. The actual cause and when the party learned it are not established at this historical checkpoint.

- [[Campaigns/Sands of Desolation/Session Journal/The Mausoleum’s Final Test|The Mausoleum’s Final Test]]: The party learns the apparent corruption originated with the Curator as a test. It defeats a monster to free the core. The apparent corruption was staged as part of the test, rather than a genuine corruption or malfunction. This resolves the mystery. The Greater Good and the network remain separate unanswered questions.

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

- [[The Mausoleum’s Unidentified Enemy]] — separate unresolved question of what the test was designed to prepare heroes to fight.

- [[Worlds/Astodan/People/The Curator|The Curator]] — apparent corruption and network.
- [[Campaigns/Sands of Desolation/Quest Board/Secure and Free the Core|Secure and Free the Core]] — completed objective.
