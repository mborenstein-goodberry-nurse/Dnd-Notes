---
type: Mystery
date: 12-08-2026
campaign: Sands of Desolation
world: Astodan
status: Unresolved
summary: Why have Gideon and the Sovereign returned together, and how did their combined forces breach the Bauble?
people:
- '[[Worlds/Astodan/People/Gideon|Gideon]]'
- '[[Worlds/Astodan/People/The Sovereign|The Sovereign]]'
- '[[Worlds/Astodan/People/Narci|Narci]]'
organizations: []
places:
- '[[Worlds/Astodan/Places/Gaia''s Cradle|Gaia''s Cradle]]'
- '[[Worlds/Astodan/Places/The Bauble|The Bauble]]'
firstSeen: '[[Campaigns/Sands of Desolation/Session Journal/Lore Galore|Lore Galore]]'
lastSeen: '[[Campaigns/Sands of Desolation/Session Journal/Thornwick Fingered Gideon... TO DEATH!!!|Thornwick Fingered Gideon... TO DEATH!!!]]'
tags: []
---

# Gideon and the Sovereign's Alliance

> [!fas-infobox|right no-title] Mystery Overview
> ## ✧ Mystery Overview ✧
> **Status:** `INPUT[inlineSelect(option(Unresolved), option(Partially Answered), option(Resolved)):status]`
>
> **First Discovered:** `=this.firstSeen`
>
> **Last Discovery:** `=this.lastSeen`
## The Question

*`=this.summary`*

## What We Know

- **[[Campaigns/Sands of Desolation/Session Journal/Lore Galore|Lore Galore]]:** The party sees Gideon (identified as an Empyrean) and the Sovereign (a fiend) together outside Gaia’s Cradle, accompanied by celestial and demonic forces. Both bear marks of their earlier encounters with the party.
- The Bauble suffers a breach and elementals fight invading forces. Their cooperation is directly observed, but how either returned, who commands them, the reason for cooperation and the means of the breach remain unknown. The siege outcome is now established, but the reasons for the alliance and the breach remain unresolved.

- **[[Campaigns/Sands of Desolation/Session Journal/Let us Battle!|Let us Battle!]]:** The attackers demand the return of something they claim to have safeguarded for millennia; the journal identifies them as the guardians of the orb halves. Their demand does not explain their alliance.
- **[[Campaigns/Sands of Desolation/Session Journal/Thornwick Fingered Gideon... TO DEATH!!!|Thornwick Fingered Gideon... TO DEATH!!!]]:** Both guardians are defeated inside [[Worlds/Astodan/Places/Gaia's Cradle|Gaia's Cradle]]; Gideon is killed and surviving invaders flee. The alliance mystery remains unresolved.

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

- [[Campaigns/Sands of Desolation/Mysteries/The Hemisphere of Gideon|The Hemisphere of Gideon]]
- [[Worlds/Astodan/People/Gideon|Gideon]]
- [[Worlds/Astodan/People/The Sovereign|The Sovereign]]
- [[Worlds/Astodan/Places/The Bauble|The Bauble]]
