---
type: Mystery
date: 12-14-2026
campaign: Sands of Desolation
world: Astodan
status: 'Partially Answered'
summary: 'The library books affect Xerac’s shrine scales; what exactly do the scales measure, what happens at full imbalance, and how do the blood and abjuration relate?'
people:
- '[[Xerac]]'
- '[[Diane]]'
- '[[Grayson]]'
- '[[Qhira]]'
- '[[Weary]]'
organizations: []
places:
- '[[Hallowed Bastion]]'
firstSeen: '[[Campaigns/Sands of Desolation/Session Journal/The Scales Tip|The Scales Tip]]'
lastSeen: '[[Part of the Ship, Part of the Crew]]'
aliases: []
tags: []
---
# [[Xerac's Shifting Scales]]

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

- **[[Campaigns/Sands of Desolation/Session Journal/The Scales Tip|The Scales Tip]] (Session 85):** The party finds a statue of Xerac holding balanced scales, a library with necromantic scrolls and a cauldron of boiling blood. Scrolls are removed and Qhira detects an abjuration enchantment on the shelves that appears to have already activated. Grayson takes a vial of blood. Diane subsequently notices the scales have shifted with Perception 34.
- The party considers a connection to taking blood, but neither the cause of the change, the function of the blood nor the abjuration effect is known. The earlier destruction of the Death Gems is not established as a cause.

> [!note]- OOC — Player theory
> Mason suspects that the statue's scales detect missing books. The removal of library materials and the apparent activation of the shelving's abjuration are possible evidence for this interpretation, but the detection mechanism, whether it responds to books or other materials, and the relationship to the blood and other shrine features remain unconfirmed.

- **[[Part of the Ship, Part of the Crew]] (Session 86):** Hisirdoux’s check of 23 establishes that removing a book alters the balance; holding it above the cauldron causes the scales to waver, and returning it prompts apparent reassessment. Magical energies of the books appear tied to the statue, whereas the cauldron itself shows no magic. Anyone and Everyone describe the blood as nourishment. This supports the missing-book hypothesis but does not establish precisely what the scales measure. The exact trigger, threshold, consequences and blood’s role are unknown.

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

- [[The Necropolis Death Gems]]
- [[The Emptying Necropolis]]
