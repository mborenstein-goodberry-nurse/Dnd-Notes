---
type: Mystery
date: 11-05-2026
campaign: Sands of Desolation
world: Astodan
status: Partially Answered
summary: "What happened to Weary's family and the Quest estate after their correspondence stopped, and how do the reports of darkness and the newly appeared keep relate?"
people:
- '[[Weary]]'
- '[[Diane]]'
- '[[Ernon Quest]]'
- '[[Divari Quest]]'
- '[[Warrick]]'
- '[[Wonder]]'
organizations: []
places:
- '[[Tangambalanga]]'
firstSeen: '[[Campaigns/Sands of Desolation/Session Journal/Session 0|Session 0]]'
lastSeen: '[[Diamonds are a Girl''s Best Friend]]'
tags: []
---
# [[The Disappearance of Weary's Family]]

> [!fas-infobox|right no-title] Mystery Overview
> ## ✧ Mystery Overview ✧
> **Status:** `INPUT[inlineSelect(option(Unresolved), option(Partially Answered), option(Resolved)):status]`
>
> **First Discovered:** `=this.firstSeen`
>
> **Last Discovery:** `=this.lastSeen`
## The Question

*`=this.summary`*

## What We Know


- [[Weary]] fled his family home after a catastrophic Wild Magic accident involving [[Warrick]], but maintained written contact with his parents, **[[Ernon Quest]]** and **[[Divari Quest]]** (names recovered from the original notes, p. 38).
- During the year after the first campaign, their letters abruptly stopped.
- Weary and [[Diane]] returned to [[Tangambalanga]], found his family missing, and searched unsuccessfully.
- Their fate was unknown when the couple received the summons to [[Isabel's Castle]].
- *Sources: player retrospective account, 2026-11-05; original Google Docs information sheets, p. 38. The resolution belongs to later sessions.*

- **[[Travel & Lore for Weary]]:** Weary and Warrick discuss the missing parents. Weary says the letters stopped and their belongings remained; neither can establish their fate. Warrick additionally reports that his wife **Wonder** is missing, a distinct but potentially connected disappearance. Nothing in this scene proves that Wonder and Weary's parents met the same fate.



- **Scope:** The knowledge question remains unresolved; the ongoing personal objective is tracked in [[Find Weary's Family]].

- **[[Diamonds are a Girl's Best Friend]]:** Garth reports disappearance of the Quest family and a newly appeared keep; the Bloomsburrow barkeep and Zorth report darkness, decay, death and plague. Family whereabouts remain unknown.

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

- [[Campaigns/Sands of Desolation/Session Journal/Session 0|Session 0]] — historical setup supplied by the player.

**Reconstruction status:** Open at the start of Session 1. Its later resolution, if any, will be recorded when the relevant session has been processed.

> [!warning]- ✧ Out-of-Character / Future Knowledge
> The player has indicated that some historical questions receive answers later in the campaign. No future revelation has been added to this pre-Session-1 mystery record.
- [[Travel & Lore for Weary]] — brothers reunite and compare what they know; disappearance remains unresolved.
