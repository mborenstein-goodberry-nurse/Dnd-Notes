---
type: Mystery
date: 12-08-2026
campaign: Sands of Desolation
world: Astodan
status: Partially Answered
summary: How does the assembled Rejuvenation Engine work, why was it divided, and can it safely reverse the Wastes?
people:
- '[[Worlds/Astodan/People/Narci|Narci]]'
- '[[Worlds/Astodan/People/Drax|Drax]]'
- '[[Campaigns/Sands of Desolation/The Party/Weary|Weary]]'
organizations: []
places:
- '[[Worlds/Astodan/Places/The Wastes|The Wastes]]'
- '[[Worlds/Astodan/Places/Gaia''s Cradle|Gaia''s Cradle]]'
firstSeen: '[[Campaigns/Sands of Desolation/Session Journal/Amorphous Dreams|Amorphous Dreams]]'
lastSeen: "[[Campaigns/Sands of Desolation/Session Journal/The Gay Clicker|The Gay Clicker]]"
aliases: []
tags: []
---

# The Rejuvenation Engine's Potential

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

- In Session 11, Drax identified the draining hemisphere as part of an ancient rejuvenation engine and suggested the completed device might affect the Wastes.
- The two halves were recovered by Session 26 and are documented joined in Session 28. Its observed capabilities and dangers are recorded in [[Campaigns/Sands of Desolation/Other/Rejuvenation Engine|Rejuvenation Engine]].
- In Sessions 50–51 the orb consumes matter and raw magic; Weary senses the risk of soul consumption.
- In Session 52, Narci explains its ancient utility purpose, postwar recovery and possible world-shaping potential. She does not know why it was divided or what happens to consumed matter. An elemental attendant takes custody; arrival at the Tree of Life is not shown.
- Its safe operation, full mechanism, and ability to reverse the Wastes remain unverified. The existing delivery objective is independent of these questions.

- **[[The Gay Clicker]] (Session 57):** The skeletal thief retrospectively identified as Skeletor grievously wounds Narci and feeds part of her body to the orb, demonstrating consumption of living tissue before taking it through a gate. Narci concludes Gideon and the Sovereign had sought to protect the halves from their enemy; this is her explanation, not proof of the orb’s eventual use or complete operating mechanism. Its latest established custody is Skeletor; current whereabouts and safe operation are unknown.
- **[[Telephone with Emily (Missed Session)]] (Session 71 — quest context only):** Ben recalls that Isabel was informed of the stolen orb and wanted it recovered. This concerns custody and objectives, not the device’s safe operation or capabilities. No new mechanism or ability to reverse the Wastes established.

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

- [[Recover or Destroy the Orb]] — separate active recovery objective, not confirmation of safe operation.

- [[Campaigns/Sands of Desolation/Mysteries/The Hemisphere of Gideon|The Hemisphere of Gideon]]
- [[Campaigns/Sands of Desolation/Other/Rejuvenation Engine|Rejuvenation Engine]]
- [[Campaigns/Sands of Desolation/Quest Board/Deliver the Hemispheres to Queen Isabel|Deliver the Hemispheres to Queen Isabel]]
- [[Campaigns/Sands of Desolation/Mysteries/The Necrotic Spires|The Necrotic Spires]]
