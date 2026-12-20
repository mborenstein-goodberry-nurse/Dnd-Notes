---
type: Mystery
date: 11-05-2026
campaign: Sands of Desolation
world: Astodan
status: Resolved
summary: 'Resolved: Billy was the shared body’s guard disguise, privately disclosed by Arthur to Thornwick; controller of
  individual acts uncertain.'
people:
- '[[Arthur Morgan]]'
- '[[Diane]]'
- '[[Weary]]'
- '[[Duke Ingrail]]'
- '[[Joey]]'
- '[[Thornwick]]'
organizations: []
places:
- '[[Ingrail''s Estate]]'
- '[[Grand Exchange]]'
firstSeen: '[[Prison Scheming|Session 2.5]]'
lastSeen: '[[Happy Hunger Games!|Session 3]]'
aliases: []
tags: []
---

# [[Who Is Billy]]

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

- During [[Prison Scheming|Session 2.5]], the guard **Billy** accompanied Joey and looked familiar to Diane; his eyes and clothes resembled [[Arthur Morgan|Arthur]].
- Billy warned Diane and, in a separate encounter, slipped [[Weary]] a lockpick.
- Billy continued to appear among Ingrail's guards in [[Happy Hunger Games!|Session 3]], while Arthur was not openly among the gladiators.
- **Retrospective DM clarification (November 2026):** Wiley recalls Arthur revealed he had been Billy **only to Thornwick**, not to the whole original party. The exact scene and how he revealed it were not recalled. The owner independently identifies the shared body as Billy. Billy was a disguise rather than a separate person or identity. This does not imply Diane or Weary knew his identity during captivity.
- The original scenes supported suspicion of a disguise. The later private disclosure establishes the answer; the precise disclosure session and the controller and motives of particular acts remain uncertain.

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

- [[Prison Scheming]] — first appearance and lockpick
- [[Happy Hunger Games!]] — guard at the estate and arena

> [!warning]- ✧ Out-of-Character / Reconstruction Provenance
> Original Session 2.5 notes and PDF p. 28; B02/B03 Session 3 recordings. On November 8, 2026, the player confirmed that Duke Ingrail was killed and **tentatively recalled Arthur as the killer, possibly disguised as Billy**. The player subsequently confirmed Arthur was Billy, and Wiley recalled a private disclosure to Thornwick only. The identity question is **Resolved** on the strength of that private disclosure; the timing and other characters’ knowledge remain uncertain. In Pass 7 Mason confirms that Billy killed Duke Ingrail and suspects Damien was controlling the shared body, but cannot confirm that controller. The original tentative recollection is preserved as historical attribution, not established Arthur agency. See [[Shared Body]].
