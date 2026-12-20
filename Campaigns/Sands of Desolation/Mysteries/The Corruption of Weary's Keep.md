---
type: Mystery
date: 12-09-2026
campaign: Sands of Desolation
world: Astodan
status: Partially Answered
summary: Tangambalanga is recovering after the keep was cleared. What sustained the necrotic magic, what became of the other
  missing residents, and was the corruption connected to the Necrotic Spires or solely to the Throne card’s challenge?
people:
- '[[Weary]]'
- '[[John Athen]]'
- '[[Wraith King]]'
- '[[Collin Moore]]'
- '[[Ernon Quest]]'
- '[[Divari Quest]]'
organizations: []
places:
- '[[Tangambalanga]]'
- '[[Weary''s Keep]]'
firstSeen: '[[Diamonds are a Girl''s Best Friend]]'
lastSeen: '[[Hit the Ground Running]]'
aliases: []
tags: []
---
# The Corruption of Weary's Keep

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

- Earlier reports in [[Diamonds are a Girl's Best Friend]] describe darkness, decay, disappearances and a newly appeared keep. Those reports establish the background. The Throne card drawn in [[A Fucking Hydra of all Things...]] grants rightful ownership of a monster-occupied keep that must be cleared before it can be claimed. The undead occupation fits that effect, but the card does not independently establish the precise source of the necrotic magic.
- **[[What the hell happened at Tangambalanga]]:** John Athen reports that monsters emerge from the keep and residents disappear. The ground is corrupted; conjured life withers. The party identifies strong necromantic energy around a spectral orc, but not its source. Weary's claim derives from the Throne card; the keep is distinct from his original family home. The corruption likely reflects the card's monster-clearing challenge, although the specific necrotic mechanism is not confirmed.
- **[[Battle for Weary's Keep]]:** Veldrin defeats the Wraith King and the possessing ghost; the leak remains unidentified after the battle. The identity and motives of the Wraith King and the ghost's master are not established.
- **[[Collin Fucks Me In-Game]]:** Diane finds no clear leak source apart from the crown's glow. Collin says he was sent and claims to have tormented the captives; he retreats after a tentacled entity intervenes. Vegetation returns and the cell ceases to prevent the parents' release. The crown still radiates necrotic magic. This establishes local improvement, not the precise source, mechanism, or a full recovery of the town.
- **Open questions:** What sustained the specific necrotic effects and imprisoning magic? What happened to the other missing residents? Was the corruption tied to the spires, or was it solely part of the Throne card's challenge? Collin's own identity and orders are tracked separately in [[Collin Moore's Allegiance]].

- **[[Hit the Ground Running]] (Session 68):** Trees and plains are recovering, and people are returning to [[Tangambalanga]]. This confirms continued improvement, not the exact source of the corruption or the fate of every missing resident.

- The keep was reclaimed and Ernon and Divari freed in Session 62, completing [[Reclaim Weary's Keep]]. The local recovery and remaining questions are separate from [[The Artifacts of Weary's Keep]] and [[Collin Moore's Allegiance]].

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

- [[The Disappearance of Weary's Family]]
- [[The Necrotic Spires]]
- [[Collin Moore's Allegiance]]
- [[The Artifacts of Weary's Keep]]
- [[Reclaim Weary's Keep]]
