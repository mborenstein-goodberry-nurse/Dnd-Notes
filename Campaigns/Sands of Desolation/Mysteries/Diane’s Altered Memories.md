---
type: Mystery
date: 11-27-2026
campaign: Sands of Desolation
world: Astodan
status: Resolved
summary: What memories were altered, and what did Diane recover?
people:
- '[[Campaigns/Sands of Desolation/The Party/Diane|Diane]]'
- '[[Worlds/Astodan/People/Gavin Aceso|Gavin Aceso]]'
- '[[Worlds/Astodan/People/Auriel Tabbris|Auriel Tabbris]]'
organizations: []
places:
- '[[Worlds/Astodan/Places/Infinite Mausoleum|Infinite Mausoleum]]'
firstSeen: '[[Campaigns/Sands of Desolation/Session Journal/A Rest Before Battle|A Rest Before Battle]]'
lastSeen: '[[Campaigns/Sands of Desolation/Session Journal/The Meetings Keep Dragon On|The Meetings Keep Dragon
  On]]'
aliases: []
tags: []
---

# Diane’s Altered Memories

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

- **Session 32 — [[Campaigns/Sands of Desolation/Session Journal/A Rest Before Battle|A Rest Before Battle]]:** Diane experienced flashes of childhood and a vision of her village burning; she pushed past a Modify Memory effect. At this checkpoint the exact recovered content and whether the spell fully ended were unknown. This is the first explicit discovery of the memory alteration; earlier private recovered fragments are documented below.

- **Session 45:** [[Campaigns/Sands of Desolation/Session Journal/The Meetings Keep Dragon On|The Meetings Keep Dragon On]] confirms Gavin sealed Diane’s traumatic memories with Modify Memory and helped restore them. She remembers Auriel’s death and the attack. The exact restoring spell remains unknown; the father and pendant questions are separate mysteries.

> [!note]- Earlier private memory — Diane (Sessions 11–12)
> In [[Campaigns/Sands of Desolation/Session Journal/Amorphous Dreams|Session 11]], Thrax helped Diane recover a childhood memory of a red-and-black, two-headed dragon destroying her home and Gavin carrying her to safety. She questioned the recovered memories in [[Campaigns/Sands of Desolation/Session Journal/We Meet the Fox|Session 12]]. These are earlier personal experiences, not a confirmed discovery of the memory seal at that point or evidence that all companions knew of them. Session 45 establishes Gavin's role; the precise restoring spell, Auriel's final words and dragon attack circumstances remain open.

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

- [[Diane’s Biological Father]] — separately resolved parentage; pendant and other circumstances remain uncertain.
- [[The Burning of Diane’s Home]] — separate attack and identity questions.

- [[Campaigns/Sands of Desolation/The Party/Diane|Diane]] — earlier private childhood memories and later recovery attempts.
- [[Campaigns/Sands of Desolation/Session Journal/A Rest Before Battle|A Rest Before Battle]] — memory alteration confronted.
