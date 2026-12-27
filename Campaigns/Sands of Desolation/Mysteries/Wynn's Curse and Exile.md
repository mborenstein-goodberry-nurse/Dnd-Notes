---
type: Mystery
date: 12-09-2026
campaign: Sands of Desolation
world: Astodan
status: Partially Answered
summary: Wynn’s sister Tessa survived and his parents are presumed dead; Chalar-Nali says exile was about pain rather than
  punishment. Why was he banished, what purpose did the Raven Queen intend, and how does the Fox’s brand work?
people:
- '[[Wynn]]'
- '[[The Fox]]'
- '[[Godric Griffith]]'
- '[[Raven Queen]]'
- '[[Frail Grim]]'
- '[[Chalar-Nali]]'
- '[[Tessa]]'
organizations: []
places:
- '[[Shadowfell (Astodan)]]'
- '[[Castle Ravenbrook]]'
- '[[Ember''s Rest]]'
firstSeen: '[[The Gay Clicker]]'
lastSeen: '[[Rest in Embers]]'
aliases: []
tags: []
---
# [[Wynn's Curse and Exile]]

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



- **[[Lore Galore]] (Session 52 — earlier account):** Wynn attributes his banishment to the Fox. This earlier general attribution supplies context; the detailed curse and exile disclosure is S57. His more specific later account identifies the Raven Queen as the one who exiled him; the Fox’s possible indirect role remains unknown.
- **[[The Gay Clicker]] (Session 57):** Wynn says the disguised Fox branded him to sever divine light; Raven Queen banished him, for unknown reasons. Fox’s coins hurt the brand. His sister was the last family member he saw.


- **[[We Go Under Mourn]] (Session 63):** Wynn says the Raven Queen never explained his exile, but he believes the Fox was involved. His parents were unaware of his banishment at the time; their present fate is unknown. His former village has persistent amber twilight. Thornwick senses necrotic energy around the brand.
- **[[Castlevania]] (Session 65):** Frail confirms that Wynn is cursed and expresses surprise at his survival. She dates the Fox's takeover to shortly after his banishment, approximately one year earlier, and suggests he may have had a purpose on the Material Plane. The exact exile date remains approximate (Wynn earlier describes it as years ago). Purpose, curse mechanism, family whereabouts and any causal connection remain unknown. Waffles' similar aura is comparison evidence only; see [[Waffles' Affliction]].

- **[[Rest in Embers]] (Session 67):** Wynn returns to his Shadar-Kai community at [[Ember's Rest]], finds [[Tessa]] alive and injured, and learns that his parents are presumed dead (no remains recovered). He is absent from the family portrait. [[Chalar-Nali]], who oversaw the exile, urges him to recognize the pain behind it rather than punishment and declines to explain the reason. The family whereabouts question has advanced; exile, intended purpose and curse mechanism remain unresolved.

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
- [[Waffles' Affliction]]
- [[Find Wynn's Home]]

> [!note]- December 27 player theory cross-reference
> See [[Shadowfell Investigation and Planar Convergence Theory]] for the alternative interpretations and investigation priorities. No new in-character discovery, prison location, cause of exile or resolution established.
