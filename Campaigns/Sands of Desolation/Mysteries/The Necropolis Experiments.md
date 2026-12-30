---
type: Mystery
date: 12-14-2026
campaign: Sands of Desolation
world: Astodan
status: "Partially Answered"
summary: 'Experiments seek to alter life; corrupted faith supplies ritual energy, a chained flesh-and-metal test demonstrated possibility, and concentrated elemental magic was found. Precise objectives, Experiment No. 3’s mimicry, individual creators and apparatus relationships remain unresolved.'
people:
- '[[Xerac]]'
- '[[Skeletor]]'
- '[[Anyone]]'
- '[[Everyone]]'
- '[[Diane]]'
- '[[Grayson]]'
- '[[Gavin Aceso]]'
organizations: []
places:
- '[[Hallowed Bastion]]'
firstSeen: "[[Campaigns/Sands of Desolation/Session Journal/Anyone and Everyone|Anyone and Everyone]]"
lastSeen: '[[Lich, Please]]'
aliases: []
tags: []
---
# [[The Necropolis Experiments]]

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

- **[[Anyone and Everyone]] (Session 84):** Grayson recalls that Xerac experimented on new undead in the Level 4 laboratory to improve their durability and usefulness. This is former-service testimony, not proof of the exact purpose of every numbered experiment.
- **[[Experimental Gloryholes]] (Session 90):** The entrance statues store energy from the corrupted faith of deceased souls, intended for rituals, infusions and experimentation. Grayson obtains **3 charges** for **1d10 additional necrotic damage** through his firearm infusion. Six numbered cells are found; Experiment No. 3 mimics Diane’s adoptive father Gavin Aceso, is hostile, and is identified as combining undead and ooze characteristics after its defeat. Anyone says the experiments are intended to alter life. Five cells remain unopened. The exact method, purpose and relationship to other apparatus are unknown.

> [!note]- OOC — Player theory
> Mason suspects Experiment No. 3 prompted Diane’s thought that Arthur could be in a cell; this is not confirmed.

- **Scope:** The reported broad purpose, stored faith’s intended use and observed mimicry answer meaningful portions of the question. The precise objectives, mechanisms and individual cells remain unknown.

- **[[Campaigns/Sands of Desolation/Session Journal/Lich, Please|Lich, Please]] (Session 91):** A chained screaming flesh-and-metal creation is described by the watchers as a failed early test which established possibility. The party disables its door mechanism without unchaining it. The Genitorium wails with souls. Throne-room crystals store concentrated elemental magic in ancient necrotic/interplanar-chaos shells; possible applications do not establish their creator or role in every experiment.

> [!warning]- December 29 — other experimental research comparator (restricted)
> Emily’s [[Worlds/Astodan/Places/The Pit|The Pit]] recollection adds body-part jars, surveillance and restraint. Sylas’s compliance research may be independent; no shared people, material or mechanism established. See [[Campaigns/Sands of Desolation/Player Knowledge & Theories/Scorpinox Magical Infrastructure Theory|Scorpinox Magical Infrastructure Theory]], [[Campaigns/Sands of Desolation/Player Knowledge & Theories/Soul and Identity Manipulation Theory|Soul and Identity Manipulation Theory]].
>
> Source: [[Reconstruction/Sands of Desolation/Production Supplemental Updates/2026-12-29 - Lore and Theory Evidence Supplement|December 29 evidence supplement]].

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

- [[Defeat the Necropolis]]
- [[The Necropolis Death Gems]]
- [[The Watchers and the Four Tombs]]
- [[The Emptying Necropolis]]
