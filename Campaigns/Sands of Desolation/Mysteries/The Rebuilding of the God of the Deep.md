---
type: Mystery
date: 12-14-2026
campaign: Sands of Desolation
world: Astodan
status: Unresolved
summary: What does Phoebe’s deity intend to rebuild, what is the nature and fate of its transformed host, and how is the transfer
  from her amulet related?
people:
- '[[Phoebe]]'
- '[[God of the Deep]]'
organizations: []
places:
- '[[Hallowed Bastion]]'
firstSeen: '[[Krack a Lackin]]'
lastSeen: '[[Krack a Lackin]]'
aliases: []
tags: []
---
# [[The Rebuilding of the God of the Deep]]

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

- **[[Krack a Lackin]] (Session 89):** Phoebe presents her amulet to the undead kraken. It fails a **DC 19 Wisdom saving throw (15)** and transforms into a larger entity resembling her deity. The deity is transferred into the host at least for the moment, thanks Phoebe and announces that he will begin his rebuilding. The entity breaks containment and floods the area. The nature of the host, intended rebuilding and future relationship with Phoebe remain unresolved; the name was not established by this specific encounter.

> [!warning]- Retrospective identity boundary
> Emily’s December 14 owner-relayed clarification identifies the deity as Cthulhu, whose name was spoken in character but unrecognized by the party. The canonical God of the Deep profile retains that alias; neither identity nor transfer establishes his permanent form, the host’s eventual fate, transfer mechanism or rebuilding plans. [[Reconstruction/Sands of Desolation/Sources/DM & Player Clarifications/2026-12-14 Supplemental Text Clarifications - Owner Relay|December 14 owner-relayed clarifications]].

> [!warning]- December 16, 2026 — restricted player clarification (OOC)
> Emily identifies [[Worlds/Astodan/People/God of the Deep|God of the Deep]] as **Cthulhu** and explains that the S89 transfer released only a fraction of his power. Phoebe and Alathrax intend to reach [[Worlds/Astodan/Places/Astofen|Astofen]] to release him properly. This adds context to the manifestation and their private goal; it does not establish precisely what “rebuilding” means, the host’s fate, the remaining function of the amulet, or how the full release would work. The in-character mystery remains Unresolved. [[Reconstruction/Sands of Desolation/Production Supplemental Updates/2026-12-16 - Production Supplemental Update|December 16 Production supplemental update]].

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

- [[God of the Deep]]
- [[Hallowed Bastion]]
- [[Defeat the Necropolis]]
