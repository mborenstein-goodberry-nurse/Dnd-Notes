---
type: Mystery
date: 11-16-2026
campaign: Sands of Desolation
world: Astodan
status: Unresolved
summary: Who is the wealthy necromancer pursuing Jonks, what do they want, and are they the same person as his second enslaver and former master?
people:
- '[[Campaigns/Sands of Desolation/The Party/Jonks]]'
organizations: []
places:
- '[[Worlds/Astodan/Places/New Phyrexia]]'
- '[[Worlds/Astodan/Places/Foo Fighters]]'
firstSeen: '[[Campaigns/Sands of Desolation/Session Journal/A Deal Broken|A Deal Broken]]'
lastSeen: '[[The Shadows Loom]]'
aliases: []
tags: []
---

# [[Who Is Pursuing Jonks]]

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

- At his introduction in [[Campaigns/Sands of Desolation/Session Journal/A Deal Broken|A Deal Broken]], Jonks said an **affluent necromancer** was after him. The individual’s name, motives, and precise relationship to Jonks were not preserved.
- During the [[Campaigns/Sands of Desolation/Session Journal/Session of Nat 20s|Session of Nat 20s]] investigation, Jonks speculated that the scarred attacker could be his former master. This is **not confirmation** that the pursuer, Jonks’s master, and the settlement murderer are the same person.


- **[[The Shadows Loom]] (Session 64):** Jonks describes his second enslavement by a necromancer, from whom he learned necromancy through observation. He believes the former master remains alive and wants to kill him, but does not know his location. This adds background without identifying the wealthy pursuer or confirming that the former master, pursuer and scarred attacker are the same person.

> [!warning]- Restricted retrospective comparison
> [[Who Devastated the Outskirts Settlement]] is resolved on the owner confirmation and Wiley’s recollection of Soren’s later confession to Diane, Grayson, Thornwick and Weary. Jonks is not among the confirmed witnesses. This does not identify Jonks’s former master or wealthy pursuer, or establish that he knew his earlier suspicion was incorrect. Retain the distinct unresolved identities; no new discovery anchor.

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

- **[[Campaigns/Sands of Desolation/Session Journal/A Deal Broken|A Deal Broken]]:** Jonks introduces the pursuit.
- **[[Campaigns/Sands of Desolation/Session Journal/Session of Nat 20s|Session of Nat 20s]]:** Jonks voices an unverified suspicion during the Outskirts investigation.

