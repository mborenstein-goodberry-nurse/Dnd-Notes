---
type: Mystery
date: 12-07-2026
campaign: Sands of Desolation
world: Astodan
status: Partially Answered
summary: "Gork’s soul was exchanged to bring Ozzy back. His unresponsive body was last confirmed with the Material Plane party in Session 68. Who received his soul, where is it, and can it be recovered?"
people:
- '[[Worlds/Astodan/People/Gork|Gork]]'
- '[[Campaigns/Sands of Desolation/The Party/Ozzy|Ozzy]]'
- '[[Campaigns/Sands of Desolation/The Party/Thornwick|Thornwick]]'
organizations: []
places:
- '[[Worlds/Astodan/Places/Helm|Helm]]'
- '[[Worlds/Astodan/Places/Gaia''s Cradle|Gaia''s Cradle]]'
- '[[Worlds/Astodan/Places/Crownsburrow|Crownsburrow]]'
firstSeen: '[[Campaigns/Sands of Desolation/Session Journal/Zach Dies Again|Zach Dies Again]]'
lastSeen: '[[Campaigns/Sands of Desolation/Session Journal/Hit the Ground Running|Hit the Ground Running]]'
aliases: []
tags: []
---

# Gork’s Soul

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

- [[Campaigns/Sands of Desolation/Session Journal/Zach Dies Again|Zach Dies Again]]: Ozzy draws Void from the [[Campaigns/Sands of Desolation/Other/Deck of Many Things|Deck of Many Things]] and returns at the cost of Gork’s soul. Thornwick grieves and damages the cart. The exchange was described as a trade, not a sale.
- Wiley confirms the Void draw. The recipient, Gork’s ultimate fate, and exchange or resurrection mechanics remain unknown.

> [!warning]- Reconstruction provenance (OOC)
> Mason retrospectively recalls being told resurrection would not work; timing and reason unknown. Do not infer permanent impossibility.

- **[[Campaigns/Sands of Desolation/Session Journal/Code Names for Gay Sex|Code Names for Gay Sex]] (Session 50):** Gork’s body survives the coach fire, badly burned.
- **[[Campaigns/Sands of Desolation/Session Journal/Lore Galore|Lore Galore]] (Session 52):** Ozzy applies burn cream to the body for longer than the recommended duration. The final physical effect is unknown. The party transports the body to Gaia’s Cradle; no return of Gork’s soul, resurrection or new evidence identifying its recipient is established.


- **[[Campaigns/Sands of Desolation/Session Journal/Hit the Ground Running|Hit the Ground Running]] (Session 68):** The body is still being transported in the Material Plane party’s cart at [[Worlds/Astodan/Places/Crownsburrow|Crownsburrow]]. It is described as marionette-like and comatose, with prior healing of injuries mentioned. [[Jimminey]] imitates Gork’s voice telepathically; no actual communication, restored soul or consciousness is established. The recipient and means of recovering the soul remain unknown.

- **Scope:** The mystery concerns the exchange, recipient, location and recovery possibilities. The action of restoring Gork is tracked in [[Campaigns/Sands of Desolation/Quest Board/Restore Gork|Restore Gork]].

- **[[Campaigns/Sands of Desolation/Session Journal/Lich, Please|Lich, Please]] (Session 91):** No new recovery or verification of the body or soul occurs during the main session.

> [!warning]- Session 91 supplemental evidence (OOC)
> Wiley identifies Gork confined in a soul stone at [[Worlds/Astodan/Places/The Demon Royale|The Demon Royale]], guarded by a lieutenant of Hell. Grayson indicates he previously could not take it. This answers part of the location question at archivist level only; recipient, exchange mechanism and recovery plan remain unknown. Do not assign this revelation to either party wholesale.
>
> *Source: [[Reconstruction/Sands of Desolation/Live Session Records/Session 91 - Reconstruction Record|Session 91 reconstruction record]].*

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

- [[Worlds/Astodan/People/Gork|Gork]]
- [[Campaigns/Sands of Desolation/The Party/Ozzy|Ozzy]]
- [[Campaigns/Sands of Desolation/The Party/Thornwick|Thornwick]]
- [[Worlds/Astodan/Places/Helm|Helm]]
