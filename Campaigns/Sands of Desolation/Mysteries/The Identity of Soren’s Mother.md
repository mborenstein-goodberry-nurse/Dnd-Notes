---
type: Mystery
date: 12-14-2026
campaign: Sands of Desolation
world: Astodan
status: Unresolved
summary: "Who is the woman Soren recognizes as his mother, what afflicted her, and why did she leave?"
people:
- '[[Soren]]'
- '[[Graves Hellborne]]'
organizations: []
places: []
firstSeen: '[[The Unforgetting]]'
lastSeen: '[[The Unforgetting]]'
aliases: []
tags: []
---
# [[The Identity of Soren’s Mother]]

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

> [!note]- Private character and OOC evidence — not shared party knowledge
> - **[[The Unforgetting]] (Session 86.5):** Soren recognizes a woman with dark hair, blue eyes, a rose tattoo, a glowing facial crack and tears turning to steam as his mother. In a later vision she wears a mask, with black ichor emerging near the tattoo, gives him a coin bearing Xander, and leaves.
> - Emily’s separate private Omnomicon research reports two deceased wives of Graves: [[Sanica Priest]], reportedly a masked head priestess who died without children, and [[Evangeline Tempest]], reportedly mother of a son and daughter who died of an unknown disease. Emily theorizes the wives may have been one person; Mason withdrew his attribution of the slug-removing shaman to Sanica and suspects Evangeline instead, but this is uncertain. The candidate links belong in this restricted comparison, not speculative visible associated-person metadata. No wife is established as Soren’s mother, no link to the separate Rose-masked woman mystery is proven, and the mechanical-being hypothesis remains speculative.

> [!warning]- December 29 — historical vision comparator (restricted)
> [[Campaigns/Sands of Desolation/Session Journal/The Unforgetting|Session 86.5]] flashback-like vision in Hell shows ichor. Strong Fox association elsewhere ([[Campaigns/Sands of Desolation/Player Knowledge & Theories/The Fox and Black Ichor Theory|The Fox and Black Ichor Theory]]) suggests potential shared phenomenon, not evidence of an actual bargain, curse, contact, biological identity or Xander coin ownership. Date and fidelity unknown; see [[Campaigns/Sands of Desolation/Player Knowledge & Theories/Graves Wives Shared Identity Theory|Graves Wives Shared Identity Theory]].
>
> Source: [[Reconstruction/Sands of Desolation/Production Supplemental Updates/2026-12-29 - Lore and Theory Evidence Supplement|December 29 evidence supplement]].

## Discoveries

> [!warning]- Session 91.5 — contact through the coin (restricted)
> [[Campaigns/Sands of Desolation/Other/Damien Castellanos|Damien]] activates the remembered [[The Wanderer's Guide to the Multiverse/Languages/Druidic|Druidic]]-inscribed coin and converses with Xander’s mother, who still recognizes him as her son, regrets leaving him and says she intends to come and help. The earlier [[Campaigns/Sands of Desolation/Session Journal/The Unforgetting|The Unforgetting (Session 86.5)]] coin bore Xander in Druidic; the new report does not repeat its inscription or design. No arrival is established. This sheds light on their relationship, but does not identify the woman as [[Campaigns/Sands of Desolation/Other/Soren|Soren]]’s mother in an independent biological sense, either named wife, her precise condition, or why she left. No public knowledge or mystery status change.
>
> *Sources: [[Campaigns/Sands of Desolation/Session Journal/The Weight of a Mantle|The Weight of a Mantle (Session 91.5)]].*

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

- [[Graves Wives Shared Identity Theory]]
- [[Graves’s Son]]
- [[Trio Origin Theory]]

> [!warning]- Stage 2 — restricted supplemental evidence
> The latest private account identifies the arriving souls as Damien and Soren in Xander’s body. A sister assists Damien in the Pirate Kingdom, unnamed. No new identification of the mother, wives or identity of the original body’s family is established. See [[Reconstruction/Sands of Desolation/Grand Campaign Review/Private Encounter - The Trio in the Pirate Kingdom|restricted private encounter]].
