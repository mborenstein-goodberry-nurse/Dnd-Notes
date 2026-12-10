---
type: Mystery
date: 12-10-2026
campaign: Sands of Desolation
world: Astodan
status: Partially Answered
summary: The Fox transformed Waffles and revived him; companions understand him to be cursed. What are the limits and effects
  of his binding, its relationship to his pact and Wynn’s brand, and the significance of the detected taint?
people:
- '[[Waffles]]'
- '[[Wynn]]'
- '[[Thornwick]]'
- '[[Frail Grim]]'
- '[[The Fox]]'
- '[[Aldren]]'
- '[[Chalar-Nali]]'
organizations: []
places:
- '[[Shadowfell (Astodan)]]'
- '[[Castle Ravenbrook]]'
- '[[Ember''s Rest]]'
firstSeen: '[[We Go Under Mourn]]'
lastSeen: '[[Rest in Embers]]'
tags: []
---
# [[Waffles' Affliction]]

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

- **[[We Go Under Mourn]] (Session 63):** Thornwick detects a magical concentration around Waffles similar to the energy around Wynn; it weakens as Waffles moves away from Wynn. The cause is not established.
- **[[The Shadows Loom]] (Session 64):** Thornwick discusses the magic around Waffles; his own dark aura is later detected at Grobnak Peak. No shared mechanism is established.
- **[[Castlevania]] (Session 65):** Frail Grim detects the Fox's lingering taint on Waffles. She says servants and cursed individuals are difficult to distinguish, and leans toward a curse without conclusively identifying it. Wynn's curse is separately confirmed. Thornwick's efreeti pact is disclosed but does not independently explain his aura. The nature, origin and effects of Waffles' affliction remain unknown.

> [!note]- Supplemental character knowledge (December 10, 2026; not a dated party discovery)
> Mason confirms that [[The Fox]] is Waffles's warlock patron and warped his Oath of the Crown tenets. This is a strong possible explanation for the taint but does not prove the detected aura is a distinct curse, an ordinary pact effect, or a shared mechanism with Wynn's brand. The extent of the Fox's influence, whether there is magical compulsion, consequences of breaking the tenets and the reason the aura weakens with distance from Wynn remain open. See [[2026-12-10 Batch 19 Waffles Supplemental Clarification]].

- **[[Waffles cries after a rock]] (Session 66):** Waffles tells a small group that the Fox transformed him and denies making a bargain. Aldren witnessed an earlier revival; Waffles does not know whether he could resist control. Their companions understand him as cursed, not evil. Aldren’s restoration promise is a separate objective in [[Restore Waffles' Form]].
- **[[Rest in Embers]] (Session 67):** Chalar-Nali warns that active Fox curses may make beings susceptible to [[Light Bomb|Light Bombs]]. Whether Waffles is vulnerable is unknown; no common mechanism with Wynn’s brand is established.

> [!note]- Private character clarification (OOC; conversation shortly before Session 66)
> Wiley describes Waffles as cursed and bound to the Fox’s will, repeatedly revived and reluctant to serve. Mason confirms that the denial of a bargain was deceptive: the transformation was part of a deal to save his life and possibly others. This supports a curse and binding, but does not identify the aura’s precise magical mechanism, the degree of compulsion, the effect of the saving throws or whether his companions know the full truth.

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

- [[Wynn's Curse and Exile]]
- [[The Fox's Rise to Power]]
- [[Restore Waffles' Form]]
