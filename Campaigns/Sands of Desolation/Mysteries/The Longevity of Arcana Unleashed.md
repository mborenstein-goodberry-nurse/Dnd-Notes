---
type: Mystery
date: 12-10-2026
campaign: Sands of Desolation
world: Astodan
status: Unresolved
summary: How are former members of Arcana Unleashed still present or active, which persisted, and what explains their apparent longevity, changed nature or possible shared identities?
people:
- '[[Godric Griffith]]'
- '[[Graves Hellborne]]'
- '[[Karnet]]'
- '[[Thrax]]'
- '[[Zayn Elrash]]'
organizations:
- '[[Arcana Unleashed]]'
places: []
firstSeen: '[[Highlander Rules]]'
lastSeen: '[[The Gay Clicker]]'
aliases: []
tags: []
---
# [[The Longevity of Arcana Unleashed]]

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

- **[[Highlander Rules]] (Session 40):** Historical portrait identifies several members of the old party, including Graves and Thrax.
- **[[The Meetings Keep Dragon On]] (Session 45) and [[Perserverance]] (Session 46):** Graves is physically present in the modern era and later departs with the twin-headed dragon. Neither his age nor the means of his continued existence is established.
- **[[The Gay Clicker]] (Session 57):** Godric, recognized as the first Griffin king and historical member, is named as Wynn's patron. His present nature is not known; patronage is not proof of ordinary physical survival.

> [!warning]- OOC supplemental evidence — December 10, 2026
> Mason recalls a clue dating the Equalizer War to roughly one thousand years ago, give or take; its precise original source and whether it dates the war's end are unverified. Distinguish this from the original briefing's approximate thousand-year war duration. The group disbanded before the war, and Godric disappeared afterward. This raises the longevity question but does not establish every member survived, continuous existence, a shared explanation, or the identity of a departing member. Journal dates are evidence anchors rather than the date of this OOC question.

> [!warning]- OOC supplemental evidence — December 11, 2026
> Two related hypotheses warrant attention: [[Campaigns/Sands of Desolation/Mysteries/Karnet and Skeletor's Identity|Karnet and Skeletor's Identity]] and [[Campaigns/Sands of Desolation/Mysteries/Thrax and Drax’s Draconic Form|Thrax and Drax’s Draconic Form]]. The first is strongly suspected by Mason following Emily’s attempted explanation and Wiley’s smile; the second has explicit verbal assent from Wiley to Zach’s statement. Neither establishes a common longevity mechanism, additional membership, or an in-character revelation. See [[Campaigns/Sands of Desolation/Player Knowledge & Theories/Karnet Is Skeletor Theory|Karnet Is Skeletor Theory]] and [[Campaigns/Sands of Desolation/Player Knowledge & Theories/Drax and Thrax Shared Identity Theory|Drax and Thrax Shared Identity Theory]].

- **Roster and evidence distinction:** [[Arcana Unleashed]]’s five historical members are [[Thrax]], [[Graves Hellborne]], [[Godric Griffith]], [[Karnet]] and [[Zayn Elrash]]. Thrax and Graves are present in the current campaign. Godric is named as Wynn’s patron; Karnet is reported as Thrax’s patron in [[Duality of Mason|Session 37]], not proof of ordinary physical survival. Zayn has no confirmed current-campaign sighting. Drax does not have established historical membership or the same documented history as Thrax. No common longevity mechanism is established; the historical roster, present manifestations, influence and physical survival are distinct.

## Discoveries

> [!warning]- Session 91.5 — historical tenure and Zayn’s private presence
> [[Worlds/Astodan/People/Zayn Elrash|Zayn]] privately appears alive and works in [[Campaigns/Sands of Desolation/Other/Damien Castellanos|Damien]]’s presence, identifying himself as a former Chosen of [[Worlds/Astodan/People/Dread|Dread]]; [[Worlds/Astodan/People/Graves Hellborne|Graves]] is described as the current Chosen of [[Worlds/Astodan/People/Hostility|Hostility]]. Emily provisionally estimates about **80 years** of service for Zayn and **100+ years** for Graves, to be verified. These are approximate tenure estimates, not ages, calendar dates, or a shared longevity mechanism. The historical Chosen roster overlaps four members of [[Worlds/Astodan/Organizations/Arcana Unleashed|Arcana Unleashed]], without confirming [[Worlds/Astodan/People/Karnet|Karnet]]/[[Worlds/Astodan/People/Skeletor|Skeletor]] identity or the present condition of other members. Zayn's private presence does not supersede either traveling party’s public knowledge or establish how he persisted.
>
> *Sources: [[Campaigns/Sands of Desolation/Session Journal/The Weight of a Mantle|The Weight of a Mantle (Session 91.5)]]; [[Reconstruction/Sands of Desolation/Sources/DM & Player Clarifications/2026-12-29 - Emily Session 91.5 Follow-Up.txt|Emily’s December 29 follow-up]].*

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

- [[The Purpose of Arcana Unleashed]]
- [[Godric Griffith's Ascension]]
- [[Graves's Concealed Apparatus]]
- [[Equalizer War]]

> [!warning]- Stage 2 — restricted supplemental evidence
> Wiley’s assent and Emily’s December 3 statement strongly corroborate Drax and Thrax's earlier shared identity; they do not explain the longevity of the original members. The identity of Karnet/Skeletor, exact chronology and mechanism remain open.
