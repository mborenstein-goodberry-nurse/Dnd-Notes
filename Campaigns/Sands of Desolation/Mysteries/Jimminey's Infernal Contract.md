---
type: Mystery
date: 12-10-2026
campaign: Sands of Desolation
world: Astodan
status: Partially Answered
summary: Absolute Damnation transformed Jimminey into an Ice Devil under Biara’s contract. What exact terms governed
  it, and can its consequences be reversed?
people:
- '[[Jimminey]]'
- '[[Alaric]]'
- '[[Biara]]'
organizations:
- '[[Red Church]]'
places:
- '[[Isabel''s Castle]]'
firstSeen: '[[Hit the Ground Running]]'
lastSeen: '[[The Unforgetting]]'
aliases: []
tags: []
---
# [[Jimminey's Infernal Contract]]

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

- **[[Hit the Ground Running]] (Session 68):** Alaric presents a contract of servitude, and Jimminey alone signs to protect his companions. Two Insight checks of 24 reveal concealed Infernal text, immediate sale of the signer’s soul, and penance involving damnation and eternal service if broken. Exact rank and terms, enforcement, release conditions and Alaric’s understanding remain unknown. No written contract is available. No adopted release objective is yet established.

- **[[Corrupted Castle Calamity]] (Session 69):** Absolute Damnation progressively petrifies Jimminey. Death during the process would send his soul to the Hells as a merregon; survival yields a different infernal transformation.
- **[[What Goes Up, Must Come Down]] (Session 70):** He accepts the transformation, becomes an Ice Devil with an ice spear, and seeks to protect Biara. After Biara falls he is banished from the Material Plane; destination and means of release are unverified. See [[Absolute Damnation]]. Jimminey is Retired, not confirmed dead. Keep Partially Answered for exact terms, reversibility and enforcement; no recovery quest has been adopted.

> [!note]- Private character evidence — Session 86.5 (not shared party knowledge)
> - **[[The Unforgetting]]:** Soren encounters an ice devil in Hell, identified out of character in Emily’s account as Jimminey. This supports his continued infernal existence after banishment but does not establish the contract’s exact terms, enforcement or reversibility. Soren’s recognition of the devil and the traveling parties’ knowledge are not established. Jimminey remains Retired.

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

- [[Absolute Damnation]] — established transformation, with full contract enforcement and reversibility still unknown.

- [[Queen Isabel's Transformation]]
- [[Survive and Defeat Biara]]
