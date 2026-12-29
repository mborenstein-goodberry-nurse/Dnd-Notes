---
type: Mystery
date: 12-10-2026
campaign: Sands of Desolation
world: Astodan
status: Unresolved
summary: What was the original purpose of Arcana Unleashed, did it achieve that purpose, and how, if at all, did its purpose relate to its disbandment and the Equalizer War?
people:
- '[[Godric Griffith]]'
- '[[Graves Hellborne]]'
- '[[Karnet]]'
- '[[Thrax]]'
- '[[Zayn Elrash]]'
- '[[Sylas]]'
organizations:
- '[[Arcana Unleashed]]'
places: []
firstSeen: '[[Highlander Rules]]'
lastSeen: '[[The Unforgetting]]'
aliases: []
tags: []
---
# [[The Purpose of Arcana Unleashed]]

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

- **[[Highlander Rules]] (Session 40):** The party encounters the historical portrait and identifies several figures. This is evidence of the group's existence, not its purpose or full roster recognition at that date.
- **[[Lore Galore]] (Session 52):** Narci identifies Sylas as the old adventuring party's armorer, mechanic and supplier; the party raises questions about the group's possible connection to Isabelle's earlier death. No shared mission is established.
- **[[The Gay Clicker]] (Session 57):** Wynn names Godric as his patron; the party recognizes him as first Griffin king and member of Arcana Unleashed.
- **[[We Go Under Mourn]] (Session 63):** A question concerning Arcana Unleashed is raised to Narci, who defers discussion to focus on the mission. The exact question is not established as the original purpose.

> [!warning]- OOC supplemental evidence — December 10, 2026
> Mason reports that Wiley and Emily directed his attention to the question of the party's purpose, saying most parties have one. Mason also reports that the group broke up before the Equalizer War and one member left. The departing member, cause of disbandment, exact chronology and original mission remain unknown. The full portrait confirms the group artwork but not the figure positions. These are retrospective clues, not knowledge automatically shared by the characters at the sessions above. First/latest journal references are evidence anchors; the explicit purpose question was raised out of character during reconstruction.

- **Open questions:** What brought the members together? What goal did they share? Was it fulfilled? Who left, and was the departure connected to the mission? Did their individual wartime activities relate to that mission? No theory is established.

> [!note]- Private character evidence — Session 86.5 (not shared party knowledge)
> - **[[The Unforgetting]]:** Soren’s vision places Graves, Zayn, Karnet, Godric and a tentatively identified Drax at an apparent soul-transfer procedure. Emily wonders whether this event contributed to the group’s dissolution. Neither their original collective mission nor the event’s chronology or causal relation to disbandment is established. The uncertain identification in the vision does not change the established historical roster: Thrax, Graves, Godric, Karnet and Zayn. Drax’s equivalent history or membership is not established; Sylas is a historical supplier, not a confirmed core member.

## Discoveries

> [!warning]- Session 91.5 — restricted evidence of a common historical undertaking
> [[Worlds/Astodan/People/Zayn Elrash|Zayn]] names five historical Chosen who took up their mantles together to stop a major named event. Four are corroborated members of [[Worlds/Astodan/Organizations/Arcana Unleashed|Arcana Unleashed]]; [[Worlds/Astodan/People/Skeletor|Skeletor]] is the different fifth name and [[Campaigns/Sands of Desolation/Player Knowledge & Theories/Karnet Is Skeletor Theory|Karnet Is Skeletor Theory]] remains unconfirmed. Emily knows what happened OOC but clarifies that [[Campaigns/Sands of Desolation/Other/Damien Castellanos|Damien]] and [[Campaigns/Sands of Desolation/Other/Soren|Soren]] do not; she cannot recall the event name. This is an important lead about a later or earlier collective undertaking, not proof why Arcana Unleashed originally formed, why it disbanded, whether it succeeded or whether the event was the [[Worlds/Astodan/History/Equalizer War|Equalizer War]]. No spoiler outreach, public discovery date or status change.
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

- [[The Longevity of Arcana Unleashed]]
- [[Godric Griffith's Ascension]]
- [[Equalizer War]]
- [[Painting - Arcana Unleashed]]

> [!warning]- Stage 2 — restricted supplemental evidence
> Emily (May 13, 2026) reports something occurred among the group’s members that led to the breakup; the nature, cause, chronology and connection to the soul-transfer procedure remain unknown. The roster at that time was recalled with Drax; Thrax is confirmed by Wiley and Mason.
