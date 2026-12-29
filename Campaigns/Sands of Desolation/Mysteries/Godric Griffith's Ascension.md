---
type: Mystery
date: 12-09-2026
campaign: Sands of Desolation
world: Astodan
status: Unresolved
summary: How did the first Griffin king become Wynn’s patron, what is his current nature, and what became of him after the Equalizer War?
people:
- '[[Godric Griffith]]'
- '[[Wynn]]'
organizations:
- '[[Arcana Unleashed]]'
places: []
firstSeen: "[[Campaigns/Sands of Desolation/Session Journal/Bring Back Bang!|Bring Back Bang!]]"
lastSeen: '[[The Gay Clicker]]'
aliases: []
tags: []
---
# [[Godric Griffith's Ascension]]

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



- **[[Highlander Rules]] (Session 40 — historical background):** Isabelle identifies Godric in the historical Arcana Unleashed portrait.
- **[[Bring Back Bang!]] (Session 55):** Wynn receives Godric’s Blessing; its precise properties and duration are undocumented. This is an earlier meaningful clue, not proof of the means of ascension.
- **[[The Gay Clicker]] (Session 57):** Wynn names Godric as patron; the party recognizes the historical king and Arcana Unleashed member. Wynn reports researching Godric through the Templars of Fate and Arbiters of Reason with little success. His current nature and means of gaining divine power remain unknown; the patron testimony is not an independently confirmed ascension or direct sighting.
- **[[What Goes Up, Must Come Down]] (Session 70 — genealogical context):** Queen Isabel’s family tree is recovered. Wiley subsequently confirms her relationship as Godric’s great-great-granddaughter; neither establishes his current nature or ascension mechanism.


> [!warning]- Retrospective lore — December 10, 2026
> Mason reports that Godric disappeared after the Equalizer War. This is supplemental lore, not an in-character discovery at any historical session. The manner and date of disappearance and how he can now act as Wynn's patron remain unknown. The broader longevity question is tracked in [[The Longevity of Arcana Unleashed]]. Retain Session 57 as the latest confirmed in-character discovery.

## Discoveries

> [!warning]- Session 91.5 — prior Chosen designation (restricted)
> [[Worlds/Astodan/People/Zayn Elrash|Zayn]] names [[Worlds/Astodan/People/Godric Griffith|Godric Griffith]] as a historical Chosen of [[Worlds/Astodan/People/Purity|Purity]]. This is a lead about an earlier role, not proof of Godric’s present divinity, current mantle, fate after the war or relationship between Chosen status and [[Campaigns/Sands of Desolation/The Party/Wynn|Wynn]]’s patronage. Earlier claims that Purity always had the same Chosen require reconciliation, not a new current appointment. No direct sighting or change to mystery status.
>
> *Sources: [[Campaigns/Sands of Desolation/Session Journal/The Weight of a Mantle|The Weight of a Mantle (Session 91.5)]]; [[Worlds/Astodan/People/Purity|Purity]].*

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

- [[The Longevity of Arcana Unleashed]]
- [[The Purpose of Arcana Unleashed]]
