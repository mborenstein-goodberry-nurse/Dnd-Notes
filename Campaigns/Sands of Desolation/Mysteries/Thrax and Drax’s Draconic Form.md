---
type: Mystery
date: 12-06-2026
campaign: Sands of Desolation
world: Astodan
status: Partially Answered
summary: How do Thrax and Drax share a draconic form, were they one individual at an earlier period, and what caused the transformation, corruption and attack?
people:
- '[[Worlds/Astodan/People/Thrax|Thrax]]'
- '[[Worlds/Astodan/People/Drax|Drax]]'
- '[[Worlds/Astodan/People/Graves Hellborne|Graves Hellborne]]'
- '[[Campaigns/Sands of Desolation/The Party/Diane|Diane]]'
- '[[Worlds/Astodan/People/Cerax|Cerax]]'
- '[[Worlds/Astodan/People/Narci|Narci]]'
organizations: []
places:
- '[[Worlds/Astodan/Places/Helm|Helm]]'
firstSeen: '[[Campaigns/Sands of Desolation/Session Journal/The Meetings Keep Dragon On|The Meetings Keep Dragon On]]'
lastSeen: '[[Campaigns/Sands of Desolation/Session Journal/Lore Galore|Lore Galore]]'
aliases: []
tags: []
---

# Thrax and Drax’s Draconic Form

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

- [[Campaigns/Sands of Desolation/Session Journal/The Meetings Keep Dragon On|The Meetings Keep Dragon On]]: Diane remembers a corrupted twin-headed dragon, with necrotic energy and a purple right eye. A similar dragon interrupts the summit.
- [[Campaigns/Sands of Desolation/Session Journal/Perserverance|Perserverance]]: The dragon states its opposition to the gathered leaders, kills them, and departs with Graves.

> [!warning]- OOC player evidence
> Thrax and Drax are the two together in draconic form; the purple eye is characteristic of Thrax. When the party learned this, the transformation mechanism, cause of corruption, and purpose of their cooperation remain unknown. Dragon age is not mechanically established.

- **[[Campaigns/Sands of Desolation/Session Journal/Lore Galore|Lore Galore]] (Session 52):** The party asks Narci about the two-headed dragon. She recognizes it but cannot explain its intentions. The original journal identifies it as Serrax (Drax and Thrax); A12 renders the name Zarax. Wiley provisionally supplies [[Worlds/Astodan/People/Cerax|Cerax]], pending a check of his notes. The combined form is distinct from Xerac. The spelling is provisional, and the transformation mechanism, corruption, and motives remain unresolved.


- **Scope:** The identity of the combined form is known; the mechanism, corruption and motives remain unanswered.

> [!warning]- OOC supplemental evidence — December 11, 2026
> Mason reports that while showing the notes and artwork, Zach asked which Thrax was depicted, then said “Oh, that’s right, that’s when Thrax and Drax were one person.” Wiley replied “Yep.” This strongly supports a shared-person interpretation for the period being discussed, beyond the already documented twin-headed form, but does not establish which period, the original identity, chronology, mechanism, or whether the statement describes Cerax. See [[Campaigns/Sands of Desolation/Player Knowledge & Theories/Drax and Thrax Shared Identity Theory|Drax and Thrax Shared Identity Theory]]. Keep the two NPC records and Cerax’s combined-form profile separate. Thrax has an established historical identity and membership in Arcana Unleashed; Drax has no confirmed equivalent historical record or membership. The shared-person evidence does not grant Drax Thrax’s history, prove Drax was a member, or establish Cerax as an additional member. No new in-character discovery date.

> [!warning]- OOC supplemental evidence — December 3 and 14, 2026
> Emily affirmed that the suggested soul separation was similar to the trio’s and said she helped Wiley develop that story. She tentatively identified Thrax as the Arcana Unleashed member; Mason confirmed Thrax’s membership on December 14, not Drax’s. These statements and the December 11 exchange strengthen the existing shared-identity theory, but do not establish original identity, procedure, chronology, transformation or new character knowledge. See [[Drax and Thrax Shared Identity Theory]]. No change to the in-character discovery date or mystery status.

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

- [[The Longevity of Arcana Unleashed]] and [[The Purpose of Arcana Unleashed]] — Thrax’s established history is not interchangeable with Drax’s.

- [[Worlds/Astodan/People/Thrax|Thrax]]
- [[Worlds/Astodan/People/Drax|Drax]]
- [[Worlds/Astodan/People/Graves Hellborne|Graves Hellborne]]
- [[Campaigns/Sands of Desolation/The Party/Diane|Diane]]

> [!warning]- Stage 2 — restricted supplemental evidence
> The shared-person interpretation is strongly corroborated by the December 3/11 accounts; the transformation, chronology, original identity and corruption remain open. Compare the restricted Intrix/Iferit and trio cases without equating mechanisms. Cerax is a combined form, provisional spelling, not a separate soul. No status change.
