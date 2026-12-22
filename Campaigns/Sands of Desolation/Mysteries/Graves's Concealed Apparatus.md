---
type: Mystery
date: 11-16-2026
campaign: Sands of Desolation
world: Astodan
status: Partially Answered
summary: "What is the concealed apparatus beneath Graves Hellborne’s appearance, why does he need it, and does it have other functions?"
people:
  - "[[Worlds/Astodan/People/Graves Hellborne]]"
  - "[[Campaigns/Sands of Desolation/The Party/Weary]]"
organizations: []
places:
  - "[[Worlds/Astodan/Places/New Phyrexia]]"
firstSeen: "[[Campaigns/Sands of Desolation/Session Journal/The Session of Surge|The Session of Surge]]"
lastSeen: "[[Campaigns/Sands of Desolation/Session Journal/A Nice Chat with the Pirate King|A Nice Chat with the Pirate King]]"
aliases: []
tags: []
---

# [[Graves's Concealed Apparatus]]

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

> [!note]- Private character discoveries — Weary
> - **[[Campaigns/Sands of Desolation/Session Journal/The Session of Surge|Session 15]]:** Temporary Truesight reveals scars, tubing and machinery concealed beneath Graves’s appearance. Only Weary is confirmed to have perceived these details; their precise function was not yet established.
> - **[[Campaigns/Sands of Desolation/Session Journal/A Nice Chat with the Pirate King|Session 15.5]]:** During the private audience, Weary **clearly recognizes life support** as one function. This is the latest direct meaningful discovery about Graves’s apparatus.
> - Graves **did not verbally confirm** its nature or purpose. The cause of his dependence, its concealment, and any **additional abilities or benefits** remain unknown. Do not promote Weary’s observation to party-wide knowledge unless disclosed.


- **Scope:** One function was privately recognized, supporting Partially Answered; necessity and other functions remain unknown. See the private evidence above.

> [!note]- Private character evidence — Session 86.5 (not shared party knowledge)
> - **[[The Unforgetting]]:** In a vision of the family farewell, Soren observes that he is connected to a machine through his chest. This provides a possible comparison with Graves’s later life-support apparatus, not evidence that they are the same machine or use the same technology. A comparative clue, not a new discovery about Graves’s apparatus; the last direct discovery remains S15.5.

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

- **[[Campaigns/Sands of Desolation/Session Journal/A Nice Chat with the Pirate King|A Nice Chat with the Pirate King]]:** Life support privately recognized by Weary in S15.5, following the S15 observation. Compare [[Worlds/Astodan/People/Graves Hellborne]] and [[Campaigns/Sands of Desolation/The Party/Weary|Weary]].

> [!warning]- Stage 2 — restricted supplemental evidence
> December 1 retrospective conversation attributes Graves’s cybernetic modifications to Zayn Elrash. Extensive replacements and enhancement fluids are qualified player recollection; Weary privately recognized life support but the complete purpose, necessity, construction and additional functions remain unresolved. No mechanical vulnerability established.
