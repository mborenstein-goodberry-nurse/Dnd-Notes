---
type: Mystery
date: 12-10-2026
campaign: Sands of Desolation
world: Astodan
status: Unresolved
summary: Why is the sea apparently receding around Astofen, and is the phenomenon connected to the spreading Wastes
  or planar convergence?
people:
- '[[Diane]]'
- '[[Weary]]'
organizations: []
places:
- '[[Astofen]]'
firstSeen: "[[Campaigns/Sands of Desolation/Session Journal/All the Homies love Garth the Guild Guard|All the Homies love Garth the Guild Guard]]"
lastSeen: "[[Campaigns/Sands of Desolation/Session Journal/Omnomicon Question Session|Omnomicon Question Session]]"
aliases: []
tags: []
---
# [[The Receding Seas of Astofen]]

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

- **[[All the Homies love Garth the Guild Guard]] (Session 58):** The Material Plane party learns that the Wastes have expanded and receding waters have begun exposing a land bridge between the Wastes and Astofen. This is reported information, not their firsthand survey of the coast.
- **[[Diamonds are a Girl's Best Friend]] (Session 59 — context):** Alathrax leaves to pursue his mission in Astofen, planning to swim toward the whirlpool near the Dwarven Forge. No established link between his mission and the receding seas.
- **[[Omnomicon Question Session]] (Session 68.5):** In response to Diane’s question about kingdoms in need, the Omnomicon reiterates that the sea appears to be receding around Astofen. No cause, extent or independent observation is established.
- **[[What Goes Up, Must Come Down]] (Session 70 — context):** Queen Isabel reports deep turmoil in Astofen, without identifying a cause or confirming the receding seas. [[Save Astofen]] tracks the agreed intervention.
- The latest meaningful discovery about the waters is S68.5; S70 is relevant quest context, not a further discovery about the phenomenon. The cause and any connection to the spreading Wastes or planar convergence remain unresolved.

> [!warning]- December 16, 2026 — restricted player clarification (OOC)
> Emily reveals a private objective for Phoebe and Alathrax’s journey to [[Worlds/Astodan/Places/Astofen|Astofen]]: to release their divine patron properly. The possibility that enemy forces intend to prevent this is considered in [[Campaigns/Sands of Desolation/Player Knowledge & Theories/The Missing Army Theory|The Missing Army Theory]]. Neither the ritual nor a military deployment has been established as the cause of the retreating sea or the reported turmoil. In-character mystery remains Unresolved. [[Reconstruction/Sands of Desolation/Production Supplemental Updates/2026-12-16 - Production Supplemental Update|December 16 Production supplemental update]].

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

- [[Omnomicon]]
- [[The Necrotic Spires]]
