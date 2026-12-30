---
type: Mystery
date: 12-03-2026
campaign: Sands of Desolation
world: Astodan
status: Resolved
summary: Thornwick was captured at the royal ball and rescued in Session 43.
people:
- '[[Campaigns/Sands of Desolation/The Party/Thornwick|Thornwick]]'
- '[[Campaigns/Sands of Desolation/The Party/Ozzy|Ozzy]]'
- '[[Campaigns/Sands of Desolation/Other/Damien Castellanos|Damien]]'
- '[[Worlds/Astodan/People/Sylas|Sylas]]'
organizations: []
places:
- '[[Worlds/Astodan/Places/The Pit|The Pit]]'
firstSeen: '[[Campaigns/Sands of Desolation/Session Journal/Highlander Rules|Highlander Rules]]'
lastSeen: '[[Campaigns/Sands of Desolation/Session Journal/We Forget Consent|We Forget Consent]]'
aliases: []
tags: []
---

# Thornwick’s Capture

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


- Wiley confirms capture during the royal ball. Thornwick went down after apparently attacking the Greymonts and was left behind. The player originally recalled a covert rescue in the following session, with Wish possibly enabling escape; Session 43 subsequently establishes the rescue date. The September 5 account still reports the capture. See [[Reconstruction/Sands of Desolation/Sources/DM & Player Clarifications/2026-12-04 and 05 Batch 12 Supplemental Clarifications|December 4–5 supplemental clarifications]].

- **Resolution (Session 43):** [[Campaigns/Sands of Desolation/Session Journal/We Forget Consent|We Forget Consent]] documents Ozzy and Damien infiltrating the prison and freeing Thornwick. Ozzy cast two Wish spells: one transported Thornwick, Damien and Thornwick’s possessions to the party; the next transported Ozzy. Sylas was encountered in the prison, but his precise responsibility for the capture is not established. Player confirms this supersedes the provisional Session 41 placement; the prison is identified by Wiley as [[Worlds/Astodan/Places/The Pit|The Pit]], a laboratory of unknown geographic location.

> [!warning]- December 29 — laboratory detail (restricted)
> Emily corroborates rescue and recalls slab restraint, body-part jars, mobile security eyes and experimental threat. [[Campaigns/Sands of Desolation/Session Journal/We Forget Consent|Session 43]] two Wish transports remain controlling; unknown location. Resolved capture remains resolved. See [[Worlds/Astodan/Places/The Pit|The Pit]].
>
> Source: [[Reconstruction/Sands of Desolation/Production Supplemental Updates/2026-12-29 - Lore and Theory Evidence Supplement|December 29 evidence supplement]].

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


- [[Campaigns/Sands of Desolation/Session Journal/We Invent Consent|We Invent Consent]]
- [[Campaigns/Sands of Desolation/The Party/Thornwick|Thornwick]]
