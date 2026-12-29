---
type: Mystery
date: 12-06-2026
campaign: Sands of Desolation
world: Astodan
status: Unresolved
summary: "Who did Graves mean when he demanded the return of his son from Arthur?"
people:
- '[[Worlds/Astodan/People/Graves Hellborne|Graves Hellborne]]'
- '[[Campaigns/Sands of Desolation/Other/Arthur Morgan|Arthur Morgan]]'
- '[[Campaigns/Sands of Desolation/Other/Damien Castellanos|Damien Castellanos]]'
- '[[Campaigns/Sands of Desolation/Other/Soren|Soren]]'
- '[[Worlds/Astodan/People/Intrix|Intrix]]'
- '[[Zayn Elrash]]'
organizations: []
places:
- '[[Worlds/Astodan/Places/Helm|Helm]]'
- '[[New Phyrexia]]'
firstSeen: '[[Campaigns/Sands of Desolation/Session Journal/Perserverance|Perserverance]]'
lastSeen: '[[The Unforgetting]]'
aliases: []
tags: []
---

# Graves’s Son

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

- [[Campaigns/Sands of Desolation/Session Journal/We Forget Consent|We Forget Consent]]: Damien recounts being raised by Graves after enslavement; Graves is believed responsible for mind-control programming, not independently verified. Intrix describes the shared system as a weapon unaware of its purpose.
- [[Campaigns/Sands of Desolation/Session Journal/Perserverance|Perserverance]]: Graves calls Arthur something resembling a virus, demands his son back, and shoots off the shared body’s leg and extracts Arthur with a separate device. The son’s identity and the device’s operation remain unconfirmed.

> [!warning]- OOC theory
> The player and Emily initially assumed Damien, but later revelations have made them unsure. No later information is imported here.

> [!note]- Private character discovery — Session 80.5
> - **[[Campaigns/Sands of Desolation/Session Journal/A Voice in the Void|A Voice in the Void]]:** Arthur hears Graves ask whether his boys will be all right and insist on seeing his son. Emily also reports that Graves apologizes directly to Arthur for forcibly separating him from Damien and Soren. These provide new evidence of concern and regret, but do not identify the son or establish the nature of the relationship between Graves and all three. Not shared party knowledge.


> [!note]- Private character evidence — Session 86.5 (not shared party knowledge)
> - **[[The Unforgetting]]:** Soren recognizes the woman in his visions as his mother and a young girl as his sister. Graves is present as a father figure. A coin bears the name Xander in Druidic; the bearer’s original identity is not confirmed. Emily’s separately reported Omnomicon inquiry describes a son and daughter of Evangeline Tempest. None establishes which soul Graves meant by his son. See [[The Identity of Soren’s Mother]] and [[Trio Origin Theory]].

## Discoveries

> [!warning]- Session 91.5 — further maternal and paternal testimony (restricted)
> Xander’s mother tells [[Campaigns/Sands of Desolation/Other/Damien Castellanos|Damien]] that she still regards him as her son; [[Worlds/Astodan/People/Zayn Elrash|Zayn]] refers to [[Worlds/Astodan/People/Graves Hellborne|Graves]] as Damien’s father. The earlier preliminary text reports a private meal where Graves had cried because he thought his son and daughter had left the kingdom. These are additional family-relationship clues, not confirmation of biological parentage, the named wives’ identities, the identity of the child in the S46 demand, or which soul Graves sought. Keep the three individuals distinct and preserve private boundaries.
>
> *Sources: [[Campaigns/Sands of Desolation/Session Journal/The Weight of a Mantle|The Weight of a Mantle (Session 91.5)]]; [[Reconstruction/Sands of Desolation/Sources/DM & Player Clarifications/2026-12 - Emily Preliminary One-Shot Texts.txt|Emily’s preliminary one-shot texts]].*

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

- [[Worlds/Astodan/People/Graves Hellborne|Graves Hellborne]]
- [[Campaigns/Sands of Desolation/Other/Arthur Morgan|Arthur Morgan]]
- [[Campaigns/Sands of Desolation/Other/Damien Castellanos|Damien Castellanos]]
- [[Campaigns/Sands of Desolation/Other/Soren|Soren]]
- [[Worlds/Astodan/People/Intrix|Intrix]]

> [!warning]- Stage 2 — restricted supplemental evidence
> The December 14 report establishes the arriving souls as Damien and Soren in Xander’s body, without a blue soul. The private encounter includes an unnamed sister who assists Damien, Graves’s deception about Arthur and Arthur’s imprisonment. This does not resolve which soul Graves meant by his son, the mother’s identity or the chronology of the procedure. See [[Reconstruction/Sands of Desolation/Grand Campaign Review/Private Encounter - The Trio in the Pirate Kingdom|restricted private encounter]].
