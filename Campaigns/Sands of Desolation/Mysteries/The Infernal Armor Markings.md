---
type: Mystery
date: 12-10-2026
campaign: Sands of Desolation
world: Astodan
status: Partially Answered
summary: Who created or owns the marked equipment, how do the reinforcement runes and glyph relate, and why do some transformed Hell Knights retain their minds and remain bound to their armor after Biara’s defeat?
people:
- '[[Weary]]'
- '[[Alaric]]'
- '[[Biara]]'
- '[[Fredrick]]'
- '[[Freddy Jr|Freddy Jr.]]'
- '[[Henry]]'
organizations:
- '[[Vindicators]]'
- '[[Red Templars]]'
places:
- '[[Griffin Empire]]'
- '[[Griffin Home]]'
firstSeen: '[[Hit the Ground Running]]'
lastSeen: '[[Campaigns/Sands of Desolation/Session Journal/Old Friends, New Allies|Old Friends, New Allies]]'
aliases: []
tags: []
---
# [[The Infernal Armor Markings]]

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

- **[[Hit the Ground Running]] (Session 68):** Weary detects concealed Infernal control and reinforcement runes on the manticore’s armor and some soldiers’ armor using True Seeing; the Vindicators’ runes flare as they mutate into half-devil hybrids. A second familiar glyph is examined. The origin and identity remain unknown.
- **[[Omnomicon Question Session]] (Session 68.5):** The Omnomicon says the reinforcement runes increase power at the cost of sanity and humanity, turning wearers into devils; the marking glyph identifies the owner or artist of the item. It does not identify either. No literal D/C monogram is established; “DC glyph” was player shorthand for the check. See [[Infernal Armor Markings]] for established lore.

- **[[What Goes Up, Must Come Down]] (Session 70):** Biara falls and the charm ends; the runes burn away the flesh of the remaining corrupted paladins in the encounter. This does not establish that every Hell Knight was destroyed.
- **[[Campaigns/Sands of Desolation/Session Journal/Old Friends, New Allies|Old Friends, New Allies]] (Session 79):** Fredrick’s sons, FJ and Henry, retain their minds and seek removal of armor fused with demonic flesh or safe passage out of Griffin Home. The party helps them escape; their curse remains unresolved. No examination establishes that their armor bears the same glyphs as the Vindicators’ armor, or that its maker or mechanism is identical.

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

- [[Infernal Armor Markings]]
- [[Queen Isabel's Transformation]]
