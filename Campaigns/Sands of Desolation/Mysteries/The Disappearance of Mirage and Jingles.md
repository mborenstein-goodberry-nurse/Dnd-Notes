---
type: Mystery
date: 11-30-2026
campaign: Sands of Desolation
world: Astodan
status: Partially Answered
summary: What happened to Mirage and Jingles, and what is the substance on Jingles’s nose?
people:
- '[[Campaigns/Sands of Desolation/The Party/Mirage|Mirage]]'
- '[[Campaigns/Sands of Desolation/The Party/Jingles|Jingles]]'
organizations: []
places:
- '[[Worlds/Astodan/Places/Sirvanna|Sirvanna]]'
- '[[Worlds/Astodan/Places/Renline|Renline]]'
firstSeen: '[[Campaigns/Sands of Desolation/Session Journal/A Whole Thang|A Whole Thang]]'
lastSeen: '[[Campaigns/Sands of Desolation/Session Journal/Pong Lenis|Pong Lenis]]'
aliases: []
tags: []
---

# The Disappearance of Mirage and Jingles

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

- [[Campaigns/Sands of Desolation/Session Journal/A Whole Thang|A Whole Thang]]: Mirage is struck and dragged away by an unidentified attacker; Jingles vanishes, leaving a clown nose coated in a strange substance, which the party jars. Neither fate is confirmed; both remain Presumed Dead, not confirmed Dead. Mirage’s symbolic burial did not include a recovered body.

- **[[Campaigns/Sands of Desolation/Session Journal/Code Names for Gay Sex|Session 50]]:** The jar was initially believed broken.
- **[[Campaigns/Sands of Desolation/Session Journal/Pong Lenis|Pong Lenis]] (Session 51):** The jar holding Jingles’s nose is established to be intact and entrusted to Isabelle. Separately spilled [[Campaigns/Sands of Desolation/Other/Pink Resin|Pink Resin]] is magical, has no identified school, originates from an **Outer Plane**, and spreads through the cart’s wood. The exact plane is unknown; the Far Realm was suggested but not established. A sample display case is commissioned. The spilled Pink Resin has not been proven identical to the strange coating on the nose. Neither character’s fate is established, nor is a direct link between the resin and the Fox’s Shadowfell origins.

> [!warning]- Restricted disappearance evidence
> The player retrospectively recalled possible Fox involvement in Jingles’s disappearance. The actual disappearance, nose and strange substance are the witnessed clues. No confirmed captor, killer or death is established; preserve the suspicion without assigning responsibility.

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

- [[Campaigns/Sands of Desolation/The Party/Mirage|Mirage]] and [[Campaigns/Sands of Desolation/The Party/Jingles|Jingles]] — individual disappearance records.
- [[Campaigns/Sands of Desolation/Other/Pink Resin|Pink Resin]] — separately analyzed, not proven to be the nose coating.
- [[Campaigns/Sands of Desolation/Session Journal/A Whole Thang|Session 34]]; [[Campaigns/Sands of Desolation/Session Journal/Code Names for Gay Sex|Session 50]]; [[Campaigns/Sands of Desolation/Session Journal/Pong Lenis|Session 51]].
