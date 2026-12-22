---
type: Mystery
date: 12-09-2026
campaign: Sands of Desolation
world: Astodan
status: Resolved
summary: Why did Queen Isabel’s behavior change? Biara impersonated her while the genuine queen was imprisoned in
  a concealed antimagic cage.
people:
- '[[Queen Isabel]]'
- '[[Alaric]]'
- '[[Garth]]'
- '[[Sir Alabaster]]'
- '[[Biara]]'
- '[[Jimminey]]'
organizations:
- '[[Red Church]]'
- '[[Old Guard]]'
- '[[Grand Arbiters]]'
- '[[Vindicators]]'
places:
- '[[Griffin Empire]]'
- '[[Griffin Home]]'
- '[[Isabel''s Castle]]'
firstSeen: '[[All the Homies love Garth the Guild Guard]]'
lastSeen: '[[What Goes Up, Must Come Down]]'
aliases: []
tags: []
---
# [[Queen Isabel's Transformation]]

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



- **[[All the Homies love Garth the Guild Guard]]:** Garth describes changed behavior, less tolerance of nonhumans and displacement of Old Guard. Zonk reports red paladins and Alabaster’s imprisonment (S59). Identity and motives unresolved at this historical checkpoint.

- **[[Hit the Ground Running]] (Session 68):** The party exposes [[Biara]], a greater succubus impersonating [[Queen Isabel]], when Jimminey casts Heat Metal. Alaric collapses as eight Vindicators transform. The genuine queen’s fate, Alaric’s awareness, the takeover’s circumstances and Alabaster’s imprisonment remain unexplained.
- **[[Omnomicon Question Session]] (Session 68.5):** The [[Omnomicon]] reports that [[Alaric]] was already a Grand Arbiter and priest of the empire; the leadership change strengthened his faith’s influence. This answers part of his rise, not the Red Church’s full aims or the original queen’s fate. The impostor’s identity is resolved, but the broader investigation remains Partially Answered. The confrontation is tracked in [[Survive and Defeat Biara]]; alliance efforts in [[Unite the Griffin Empire]].

- **[[Corrupted Castle Calamity]] (Session 69):** Alaric struggles with the revelation and initially does not side decisively with the party.
- **[[What Goes Up, Must Come Down]] (Session 70):** Biara is defeated; Alaric assists the search. The genuine Isabel is found alive in an antimagic cage behind a magically concealed wall and freed. The primary question is answered. How the takeover was accomplished, the Red Church’s broader aims and Alabaster’s imprisonment remain historical loose ends; no separate adopted investigation established. Biara’s deception and Alaric’s later assistance do not establish his knowing participation or that every Red Church member knew of the impersonation.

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

- [[Return Queen Isabel]] — genuine queen rescued in Session 70.
- [[Survive and Defeat Biara]]
- [[Unite the Griffin Empire]]
- [[The Infernal Armor Markings]]
