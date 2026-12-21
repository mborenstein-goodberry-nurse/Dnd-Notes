---
type: Mystery
date: 11-13-2026
campaign: Sands of Desolation
world: Astodan
status: Resolved
summary: Who was Amorpha’s dream visitor?
people:
- "[[Amorpha]]"
- "[[Worlds/Astodan/People/Graves Hellborne]]"
organizations: []
places:
- "[[Worlds/Astodan/Places/New Phyrexia]]"
firstSeen: "[[Amorphous Dreams|Session 11]]"
lastSeen: "[[Campaigns/Sands of Desolation/Session Journal/The Session of Surge|The Session of Surge]]"
aliases: []
tags: []
---
# [[Who Is Amorpha's Dream Visitor]]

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

- **[[Amorphous Dreams|Session 11]]:** [[Amorpha]] dreamed of a scarred, pirate-like figure who described himself as the **King of the Desert**. No reliable identity or motive was established.
- **[[We Meet the Fox|Session 12]]:** Amorpha experienced a further night-watch vision of a pirate-like figure. The resemblance raises a possible connection to the earlier dream, but does not yet prove both manifestations came from the same being.
- **As of Session 12**, the figure’s identity, aims, and connection to Amorpha remained unknown.
- **[[Campaigns/Sands of Desolation/Session Journal/The Session of Surge|Session 15]]:** The DM confirms Amorpha recognizes [[Worlds/Astodan/People/Graves Hellborne|Graves Hellborne]] as her dream visitor. **His identity is known to Amorpha; his purpose and connection to her remain unresolved.** Do not presume the recognition was disclosed to other party members.


- **Resolution:** Amorpha recognizes Graves; his motives and the nature of the visits remain unknown, but the identity question is answered. Retain these uncertainties as context, without creating a separate investigation solely for completeness.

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

- [[Campaigns/Sands of Desolation/Session Journal/Amorphous Dreams|Session 11]] — initial dream.
- [[Campaigns/Sands of Desolation/Session Journal/We Meet the Fox|Session 12]] — night-watch vision.
- [[Campaigns/Sands of Desolation/Session Journal/The Session of Surge|Session 15]] — DM explicitly confirms Amorpha recognizes Graves Hellborne as the figure from her earlier dreams. **Identity answered; purpose unresolved.**

> [!warning]- ✧ Out-of-Character / Reconstruction Provenance
> The two earlier appearances were not conclusively equated at the time. Session 15 provides an explicit recognition of Graves Hellborne as Amorpha's dream visitor; his motives and the precise nature of the visits remain unresolved.
