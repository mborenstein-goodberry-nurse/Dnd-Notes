---
type: Mystery
date: 12-08-2026
campaign: Sands of Desolation
world: Astodan
status: "Resolved"
summary: "Why did Gideon and the Sovereign work together? Narci concludes that both guarded the orb halves to protect the world from the undead."
people:
- '[[Gideon]]'
- '[[The Sovereign]]'
- '[[Narci]]'
organizations: []
places:
- '[[Gaia''s Cradle]]'
- '[[The Bauble]]'
firstSeen: '[[Lore Galore]]'
lastSeen: '[[The Gay Clicker]]'
aliases: []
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
>
> **Aliases:** `INPUT[inlineList:aliases]`
## The Question

*`=this.summary`*

## What We Know


- **[[Lore Galore]]:** The party sees Gideon (identified as an Empyrean) and the Sovereign (a fiend) together outside Gaia’s Cradle, accompanied by celestial and demonic forces. Both bear marks of their earlier encounters with the party.
- The Bauble suffers a breach and elementals fight invading forces. Their cooperation is directly observed, but how either returned, who commands them, the reason for cooperation and the means of the breach remain unknown. At that point the reasons for the alliance and the breach were unresolved.

- **[[Let us Battle!]]:** The attackers demand the return of something they claim to have safeguarded for millennia; the journal identifies them as the guardians of the orb halves. Their demand does not explain their alliance.
- **[[Thornwick Fingered Gideon... TO DEATH!!!]]:** Both guardians are defeated inside [[Gaia's Cradle]]; both are killed and surviving invaders flee. Their purpose was not yet established.

- **[[The Gay Clicker]]:** Narci concludes the guardians were protecting the orb halves from the undead. Their earlier demand to recover the artifact they claimed to have guarded, the observed cooperation and the ensuing undead theft support Narci’s explanation of their common purpose. This is a sufficiently supported in-world explanation to close the central mystery, not independent proof of every motive. Their means of return, original guardianship, the mechanics of the breach and the origin of the alliance remain open historical questions.

> [!warning]- Contemporaneous corroboration — January 9, 2026 (OOC)
> Emily described the opponents as “the good guys” in a Discord exchange during Session 56, before Narci’s Session 57 explanation. Mason identifies the likely referents as Gideon and the Sovereign. This supports the already established protective purpose but is not a separate in-world disclosure or moral-alignment determination. The central mystery remains resolved and the historical loose ends remain open. [[Reconstruction/Sands of Desolation/Sources/DM & Player Clarifications/Emily's Hints 2026 Q1.txt|Emily’s Q1 2026 Discord hints]]; [[Reconstruction/Sands of Desolation/Production Supplemental Updates/2026-12-15 - Production Supplemental Update|December 15 Production supplemental update]].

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

- [[The Hemisphere of Gideon]]
- [[Gideon]]
- [[The Sovereign]]
- [[The Bauble]]
