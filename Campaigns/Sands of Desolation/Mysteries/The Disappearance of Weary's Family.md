---
type: Mystery
date: 11-05-2026
campaign: Sands of Desolation
world: Astodan
status: Resolved
summary: What happened to Ernon and Divari Quest, and why did contact with Weary cease?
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
- '[[Weary''s Keep]]'
firstSeen: '[[Campaigns/Sands of Desolation/Session Journal/Session 0|Session 0]]'
lastSeen: '[[Collin Fucks Me In-Game]]'
aliases: []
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
>
> **Aliases:** `INPUT[inlineList:aliases]`
## The Question

*`=this.summary`*

## What We Know


- [[Weary]] fled his family home after a catastrophic Wild Magic accident involving [[Warrick]], but maintained written contact with his parents, **[[Ernon Quest]]** and **[[Divari Quest]]** (names recovered from the original notes, p. 38).
- During the year after the first campaign, their letters abruptly stopped.
- Weary and [[Diane]] returned to [[Tangambalanga]], found his family missing, and searched unsuccessfully.
- Their fate was unknown when the couple received the summons to [[Isabel's Castle]].
- *Sources: player retrospective account, 2026-11-05; original Google Docs information sheets, p. 38. The resolution belongs to later sessions.*

- **[[Travel & Lore for Weary]]:** Weary and Warrick discuss the missing parents. Weary says the letters stopped and their belongings remained; neither can establish their fate. Warrick additionally reports that his wife **Wonder** is missing, a distinct but potentially connected disappearance. Nothing in this scene proves that Wonder and Weary's parents met the same fate.



- **Scope:** The knowledge question was distinct from the personal objective tracked in [[Find Weary's Family]].

- **[[Diamonds are a Girl's Best Friend]]:** Garth reports disappearance of the Quest family and a newly appeared keep; the Bloomsburrow barkeep and Zorth report darkness, decay, death and plague. Family whereabouts remain unknown.

- **[[What the hell happened at Tangambalanga]] (Session 60):** Weary finds Ernon and Divari alive, imprisoned in a bone-cell dungeon beneath the keep. Their attempts to escape are obstructed by powerful magic. They describe a crowned undead captor. Weary asks them to trust Warrick, whom he has forgiven.
- **[[Battle for Weary's Keep]] (Session 61):** The Wraith King is defeated, but their rescue is not yet established.
- **[[Collin Fucks Me In-Game]] (Session 62):** Both parents are freed. Ernon explains that they feared Warrick was coming after them and hid in the mountains. They descended after hearing about newly available land and were captured by what Ernon believes was a wraith. He reports that they had no sending stone, explaining the failure of Weary's earlier magical contact attempts. Weary gives him a stone for future communication. This is Ernon's testimony, not independent proof that Warrick intended harm. The precise logistics of the stopped letters are not separately established.
- **Resolution:** The central disappearance question is answered: the parents hid out of fear, were captured while investigating the land, and have been found and freed. The keep's origins, corruption, and fate of other missing residents are distinct questions tracked in [[The Corruption of Weary's Keep]]. Wonder's disappearance is not resolved by this reunion.

- **[[Hit the Ground Running]] (Session 68 — subsequent confirmation):** Ernon and Divari are reunited with Weary during Tangambalanga’s recovery. This confirms the family’s reunion but does not advance the last meaningful discovery beyond Session 62; no reconciliation with Warrick is established here.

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

- [[Travel & Lore for Weary]] — brothers reunite and compare what they know; the disappearance was unresolved at that time.
- [[The Corruption of Weary's Keep]] — remaining questions about the estate and local corruption.
- [[Reclaim Weary's Keep]] — rescue and reclamation completed in Session 62.
