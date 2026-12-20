---
type: Mystery
date: 11-30-2026
campaign: Sands of Desolation
world: Astodan
status: Unresolved
summary: What was the significance of Damien, Isabelle and the crash in Owlbear’s vision?
people:
- '[[Campaigns/Sands of Desolation/The Party/Noisy Owlbear|Noisy Owlbear]]'
- '[[Campaigns/Sands of Desolation/The Party/Isabelle|Isabelle]]'
- '[[Campaigns/Sands of Desolation/Other/Damien Castellanos|Damien Castellanos]]'
organizations: []
places:
- '[[Worlds/Astodan/Places/Sirvanna|Sirvanna]]'
firstSeen: '[[Campaigns/Sands of Desolation/Session Journal/Into Sirvana|Into Sirvana]]'
lastSeen: '[[Campaigns/Sands of Desolation/Session Journal/Into Sirvana|Into Sirvana]]'
aliases: []
tags: []
---

# Owlbear’s Vision of the Past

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

- [[Campaigns/Sands of Desolation/Session Journal/Into Sirvana|Into Sirvana]]: A peyote-triggered Wild Magic surge shows Damien on a balcony with Isabelle below; a crash ends the vision. The party decides to investigate in Sirvana proper.

> [!warning]- Restricted comparative evidence
> Emily's retrospective clarification associated with [[Campaigns/Sands of Desolation/Session Journal/The Meetings Keep Dragon On|Session 45]] states that Damien vouched for Isabelle out of guilt for killing her and destroying her empire. This is a potentially relevant historical lead, not confirmation that Owlbear witnessed this event or that the crash depicted the killing. The exact scene, date, location, cause of the crash and disclosure to other characters are unestablished. This vision concerns an unidentified past event and has no established endpoint. Retain Unresolved and S35 as the last dateable discovery; do not import private guilt as shared knowledge or consult unrevealed Wild Magic outcomes.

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

- [[Campaigns/Sands of Desolation/Session Journal/Into Sirvana|Session 35]] — original vision and investigation decision.
- [[Campaigns/Sands of Desolation/The Party/Noisy Owlbear|Noisy Owlbear]]; [[Campaigns/Sands of Desolation/Other/Damien Castellanos|Damien]]; [[Campaigns/Sands of Desolation/The Party/Isabelle|Isabelle]] — participants or figures depicted; their physical presence at the vision is not established.
