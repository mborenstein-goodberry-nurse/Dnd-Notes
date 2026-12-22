---
type: Mystery
date: 12-09-2026
campaign: Sands of Desolation
world: Astodan
status: Partially Answered
summary: What are the functions and origins of the ring, necklace, longsword, crown and cursed skull found at Weary’s Keep,
  and are they related to one another or to the necrotic effects?
people:
- '[[Hisirdoux]]'
- '[[Jimminey]]'
- '[[Weary]]'
- '[[Wraith King]]'
organizations: []
places:
- '[[Weary''s Keep]]'
firstSeen: '[[What the hell happened at Tangambalanga]]'
lastSeen: '[[Collin Fucks Me In-Game]]'
aliases: []
tags: []
---
# The Artifacts of Weary's Keep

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

- **[[What the hell happened at Tangambalanga]]:** Hisirdoux acquires the [[Ring of Screech]], which permits unlimited use of Thaumaturgy solely to amplify her voice. It becomes heavier near Jimminey, who has recovered the [[Inscribed Golden Necklace]]. The necklace has no confirmed function, and no causal link is established.
- **[[Battle for Weary's Keep]]:** The ring glows green. The [[Green-Glowing Longsword]] and [[Gold-and-Silver Crown]] appear to share its metal; Jimminey's pocket also glints. Hisirdoux recovers the [[Cursed Skull]], which is cursed and associated with an entity in the manor. Her Arcana check of 27 identifies the curse and associated entity; damaging the skull is not expected to harm that entity. The sword is identified as a magical longsword, but no additional combat properties are established. Weary wears the crown without an immediate effect.
- Hostile actions coincide with ability-score reductions. The party cannot establish whether the artifacts cause these losses. The sword-and-crown combination is a theory, not a tested function.
- **[[Collin Fucks Me In-Game]]:** The crown survives Weary’s destruction and still radiates necrotic energy after the keep begins to recover (Arcana 23). Ernon does not recognize it. The skull's final custody remains unclear.
- Some individual properties are known, but the remaining functions, origins, possible common purpose and connection to the local corruption remain unresolved. “Artifacts” is a narrative grouping, not an established item rarity. The [[Trembling Tome]] is a separate discovery; no connection to this possible group of objects is established.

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

- [[The Corruption of Weary's Keep]]
- [[Collin Moore's Allegiance]]
- [[Ring of Screech]]
- [[Inscribed Golden Necklace]]
- [[Green-Glowing Longsword]]
- [[Gold-and-Silver Crown]]
- [[Cursed Skull]]
