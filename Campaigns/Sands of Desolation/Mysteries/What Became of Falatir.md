---
type: Mystery
date: 12-08-2026
campaign: Sands of Desolation
world: Astodan
status: Partially Answered
summary: What became of Falatir after his sacrifice and bargains, and what claim does
  Xerac or the Fox have over him?
people:
- '[[Campaigns/Sands of Desolation/The Party/Falatir|Falatir]]'
- '[[Campaigns/Sands of Desolation/The Party/Isabelle|Isabelle]]'
- '[[Worlds/Astodan/People/Xerac|Xerac]]'
- '[[Worlds/Astodan/People/The Fox|The Fox]]'
organizations: []
places: []
firstSeen: '[[Campaigns/Sands of Desolation/Session Journal/Falatir''s Sacrifice|Falatir''s
  Sacrifice]]'
lastSeen: '[[Campaigns/Sands of Desolation/Session Journal/Lore Galore|Lore Galore]]'
aliases: []
tags: []
---

# What Became of Falatir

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

- **[[Campaigns/Sands of Desolation/Session Journal/We Give a Celestial a Piss Kink|Session 4]]:** Falatir signed Xerac’s contract to obtain a shard, promising his soul and service after death; the claim could pass to Xerac’s successor. The ultimate enforcement and identity of any successor are unknown.
- **[[Campaigns/Sands of Desolation/Session Journal/Falatir's Sacrifice|Session 9]]:** Falatir sacrificed himself in connection with Isabelle’s return. Wiley retrospectively confirms that he expended his life to restore Isabelle; this establishes the purpose of the sacrifice, not his permanent death, present location or ultimate fate. Preserve Presumed Dead rather than confirmed Dead.
> [!note]- Private testimony and later recollection
> In Session 12, the Fox privately claimed he traded himself into servitude for her partial return. In Session 52, Isabelle recalls the Fox’s claim that the lich absorbed Falatir and its offer to restore him in exchange for compliance. These are attributed, unverified claims; do not infer the Fox or Xerac presently possesses the soul or establish which claim takes precedence.
- The precise effect of Xerac’s earlier contract and Falatir’s present state, location and freedom remain unknown. Isabelle’s primary restoration objective concerns her own soul; no separate rescue or resurrection quest is established.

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

- [[Campaigns/Sands of Desolation/Mysteries/Falatir's Search|Falatir's Search]]
- [[Campaigns/Sands of Desolation/Mysteries/Falatir's Concealed Coin|Falatir's Concealed Coin]]
- [[Campaigns/Sands of Desolation/Session Journal/We Meet the Fox|We Meet the Fox]]
- [[Campaigns/Sands of Desolation/Session Journal/Lore Galore|Lore Galore]]
