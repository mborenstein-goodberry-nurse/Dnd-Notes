---
type: Mystery
date: 12-10-2026
campaign: Sands of Desolation
world: Astodan
status: Partially Answered
summary: Where is the Raven Queen imprisoned, what binds her, what is her condition, and how do Jonks’s marks, renewed devotion and raven transformation relate to her and the Fox’s offer concerning JJ?
people:
- '[[Raven Queen]]'
- '[[The Fox]]'
- '[[Frail Grim]]'
- '[[Wynn]]'
- '[[Narci]]'
- '[[Chalar-Nali]]'
- '[[Jonks]]'
- '[[Frell]]'
organizations: []
places:
- '[[Shadowfell (Astodan)]]'
- '[[Castle Ravenbrook]]'
- '[[Ember''s Rest]]'
firstSeen: '[[Lore Galore]]'
lastSeen: '[[Campaigns/Sands of Desolation/Session Journal/A Change of Feathers|A Change of Feathers]]'
aliases: []
tags: []
---
# [[The Raven Queen's Imprisonment]]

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

- **[[Lore Galore]] (Session 52):** Narci describes the Fox beating back the Raven Queen; the precise circumstances are not known.
- **[[We Go Under Mourn]] (Session 63):** The Queen is missing, and Narci suggests Castle Ravenbrook as a source of information.
- **[[Castlevania]] (Session 65):** Frail Grim says the Queen is trapped and bound by powerful magic, attributes her cage to the Fox, and researches means to restore her. Her exact location, current state and nature of the binding remain unknown. This is Frail's testimony, not a firsthand sighting. The knowledge question is separate from the practical objective of freeing her.

- **[[Rest in Embers]] (Session 67):** [[Chalar-Nali]] reports that the Raven Queen remains imprisoned in the Shadowfell rather than on another plane. Her testimony narrows the search without providing a precise location, current condition or mechanism. The objective to free her remains in [[Free the Raven Queen]].

- **[[Campaigns/Sands of Desolation/Session Journal/Back from the Break!|Back from the Break!]] (Session 75):** The Fox offers Jonks a chance to see JJ again; their discussion reveals Jonks’ existing connection to the Raven Queen to those present. The offer’s terms, the marks’ function and the Queen’s location or binding are not established. JJ’s death in [[Campaigns/Sands of Desolation/Session Journal/Two Against the Night|Two Against the Night]] does not establish his soul’s destination.

- **[[Campaigns/Sands of Desolation/Session Journal/A Change of Feathers|A Change of Feathers]] (Session 77):** Frell marks Jonks; his fox features vanish and raven features emerge. The subsequent recap confirms his devotion to the Raven Queen. This does not establish that she is free, where she is held, her present condition, her personal involvement in the transformation, a complete removal of the Fox’s influence, or the fate of JJ’s soul.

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
- [[Wynn's Curse and Exile]]
- [[Free the Raven Queen]]

> [!note]- December 27 player theory cross-reference
> See [[Shadowfell Investigation and Planar Convergence Theory]] for the alternative interpretations and investigation priorities. No new in-character discovery, prison location, cause of exile or resolution established.
