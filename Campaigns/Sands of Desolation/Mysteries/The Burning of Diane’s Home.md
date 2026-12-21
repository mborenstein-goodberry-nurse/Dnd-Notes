---
type: Mystery
date: 12-03-2026
campaign: Sands of Desolation
world: Astodan
status: Partially Answered
summary: What was Thrax’s role in the attack on Diane’s childhood home?
people:
- '[[Campaigns/Sands of Desolation/The Party/Diane|Diane]]'
- '[[Worlds/Astodan/People/Thrax|Thrax]]'
- '[[Worlds/Astodan/People/Drax|Drax]]'
- '[[Worlds/Astodan/People/Cerax|Cerax]]'
- '[[Worlds/Astodan/People/Gavin Aceso|Gavin Aceso]]'
- '[[Worlds/Astodan/People/Auriel Tabbris|Auriel Tabbris]]'
organizations: []
places:
- '[[Sun Home]]'
firstSeen: '[[Campaigns/Sands of Desolation/Session Journal/Burn that shit|Burn that shit]]'
lastSeen: '[[Campaigns/Sands of Desolation/Session Journal/Perserverance|Perserverance]]'
aliases: []
tags: []
---

# The Burning of Diane’s Home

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


> [!note]- Earlier private memory context — Diane
> In [[Campaigns/Sands of Desolation/Session Journal/Amorphous Dreams|Session 11]], Thrax helped Diane recover a childhood memory of a red-and-black, two-headed dragon destroying her home and Gavin rescuing her. This is a personal recollection rather than an identification of the dragon at that checkpoint; see [[Diane’s Altered Memories]].

- Diane recognizes Thrax’s roar in Session 38. Her tentative retrospective recollection of recognizing his responsibility is not definitive proof; disclosure is unknown.

- [[Campaigns/Sands of Desolation/Session Journal/The Meetings Keep Dragon On|The Meetings Keep Dragon On]]: Diane’s recovered memories show a twin-headed dragon, corruption, a purple right eye and her mother Auriel’s death. Gavin describes fire and acid and rescues Diane. The player retrospectively identifies Thrax and Drax as the combined dragon and believes it was the same creature; the actual cause of its corruption and motive for the earlier attack remain unresolved. The Session 46 summit attack is deliberate, but does not establish the childhood attack’s motive. The combined draconic form of Thrax and Drax is established retrospectively as Cerax; the childhood attacker identification is strongly supported but not an independently verified chronology. The association links are comparative/current retrospective context, not proof of what Diane or other party members knew at the original encounter.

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

- [[Diane’s Altered Memories]] — memory recovery; separate resolved question.
- [[Thrax and Drax’s Draconic Form]] — combined identity, nature and corruption still under investigation.


- [[Campaigns/Sands of Desolation/Session Journal/Burn that shit|Burn that shit]]
- [[Campaigns/Sands of Desolation/The Party/Diane|Diane]]
- [[Worlds/Astodan/People/Thrax|Thrax]]
