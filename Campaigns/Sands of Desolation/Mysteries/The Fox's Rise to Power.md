---
type: Mystery
date: 12-08-2026
campaign: Sands of Desolation
world: Astodan
status: Partially Answered
summary: The Fox rules the Shadowfell and reportedly commands Nightwalkers and destroys communities in reprisal. How did it
  rise, who helped it, and what does it seek through curses, bargains, marks and a suspected undead army?
people:
- '[[The Fox]]'
- '[[Narci]]'
- '[[Wynn]]'
- '[[Raven Queen]]'
- '[[Frail Grim]]'
- '[[Chalar-Nali]]'
- '[[Waffles]]'
organizations: []
places:
- '[[Shadowfell (Astodan)]]'
- '[[City of Brass (Shadowfell)]]'
- '[[Castle Ravenbrook]]'
- '[[Ember''s Rest]]'
firstSeen: '[[Lore Galore]]'
lastSeen: '[[Rest in Embers]]'
tags: []
---
# The Fox's Rise to Power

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


- **[[Lore Galore]]:** Narci identifies the symbol Wynn draws as the Fox. It appeared in the Shadowfell within roughly twenty years and quickly beat back the Raven Queen. Narci believes it had help but does not identify a helper. Wynn states it banished him to this plane.
- Narci identifies the Fox as the maker of cursed coins and a creature offering bargains on this plane. The five coins Weary relinquishes display a curse and necromantic aura. The larger purpose of those bargains, the Fox’s nature and its benefactor remain unknown.
- Earlier encounters provide relevant context without demonstrating that every coin or token is the same object.

- **[[The Gay Clicker]]:** Wynn says the Fox rules the Shadowfell after the Raven Queen lost control, branded him and attempted to sever his light. Suspects an undead army. Exact ascent mechanism and why Wynn was exiled unknown.


- **[[We Go Under Mourn]] (Session 63):** Narci identifies the Fox as the current ruler and locates its refuge in the Shadowfell counterpart of the City of Brass. The recent planar merger is distinct from Wynn's earlier departure.
- **[[Castlevania]] (Session 65):** Frail Grim reports that the Fox began taking control shortly after Wynn's banishment, approximately one year earlier. She attributes the Queen's cage to the Fox. This does not contradict Narci's earlier estimate that it appeared within roughly twenty years: appearance and takeover may be different events. Its helpers, means of conquest and ultimate goals remain unknown. The causal relationship to Wynn's exile is unproven. The Queen's location and condition are tracked separately in [[The Raven Queen's Imprisonment]].

- **[[Rest in Embers]] (Session 67):** [[Chalar-Nali]] attributes the destruction of [[Ember's Rest]] to the Fox and its Nightwalkers, blaming a fire in its hunting grounds. The party recognizes a possible connection to its earlier fire. Char describes patrols and spire guardians; the mechanism of their obedience is unknown. The departing party is told it has been marked, but the marker and effect are unconfirmed. The evidence does not establish the Fox’s helpers or ultimate goals.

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

- [[The Fox's Cursed Coins]]
- [[The Fox's Token]]
- [[Falatir's Search]]
- [[The Fox]]

- [[The Raven Queen's Imprisonment]]
- [[Wynn's Curse and Exile]]
- [[Waffles' Affliction]]
