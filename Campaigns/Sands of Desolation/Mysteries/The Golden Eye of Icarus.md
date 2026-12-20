---
type: Mystery
date: 11-05-2026
campaign: Sands of Desolation
world: Astodan
status: Unresolved
summary: Who controlled the golden eye that followed Diane through the middle tower? Gideon is strongly suspected from player recollection, but not confirmed.
people: ["[[Diane]]"]
organizations: []
places: ["[[Tower of Icarus]]"]
firstSeen: "[[Battle for the Bulge]]"
lastSeen: "[[Battle for the Bulge]]"
aliases: []
tags: []
---

# [[The Golden Eye of Icarus]]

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


- **Session 5 / B08 (high-confidence assignment):** [[Diane]] saw a small golden eye moving overhead in the middle tower and tracking the company. Other companions could not see it even when she pointed it out.
- It traveled toward a concealed hatch by the central chamber and disappeared. A return search found no trace of the eye.
- No creator, controlling entity, or purpose was identified at this checkpoint. A separate player theory proposes it was scouting for Gideon, but this is not confirmed.

> [!note]- Supplemental player recollection (December 13, 2026)
> Mason estimates 90% certainty that the golden eye belonged to [[Gideon]]. This supports [[Gideons Golden Eye Theory|the existing player theory]], not confirmed in-world identification. No evidence establishes that Gideon controlled the later incidents tracked in [[Who Is Scrying on the Party]]. The mystery remains Unresolved.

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

- [[Who Is Scrying on the Party]] — broader recurring surveillance; connection to the golden eye remains unconfirmed.

- [[Campaigns/Sands of Desolation/Player Knowledge & Theories/Gideons Golden Eye Theory|Theory: The golden eye was Gideon's watcher]]

- [[Campaigns/Sands of Desolation/Session Journal/Battle for the Bulge|First documented session]]
- [[Campaigns/Sands of Desolation/Session Journal/Battle for the Bulge|Most recent documented session]]

> [!warning]- Out-of-Character / Reconstruction Provenance
> Established from recording B08 and the historical Session 5 journal. The player retrospectively recognized the events in B08 as Session 5 material on 2026-11-08; the session association is **high confidence**, although an independent recording date does not survive. Gideon controlling the eye remains an **unconfirmed player theory**. No later revelations are asserted.
