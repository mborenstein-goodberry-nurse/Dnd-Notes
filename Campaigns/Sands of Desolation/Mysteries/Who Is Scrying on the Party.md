---
type: Mystery
date: 12-13-2026
campaign: Sands of Desolation
world: Astodan
status: Unresolved
summary: Who is behind the recurring surveillance of the adventurers, why, and are the active scrying effects and other observations connected?
people:
- '[[Diane]]'
- '[[Weary]]'
- '[[Isabelle]]'
- '[[Ozzy]]'
- '[[Thornwick]]'
- '[[BearCrest]]'
- '[[Veldrin]]'
organizations: []
places:
- '[[Griffin Home]]'
- '[[Sparrow]]'
- '[[Tower of Icarus]]'
- '[[Sun Home]]'
- '[[Shadowfell (Astodan)]]'
- '[[Western Border Gate]]'
firstSeen: '[[Battle for the Bulge]]'
lastSeen: '[[Campaigns/Sands of Desolation/Session Journal/Penny in the Air...|Penny in the Air...]]'
aliases: []
tags: []
---
# [[Who Is Scrying on the Party]]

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

- **[[Battle for the Bulge]] (Session 5; earliest possible lead):** Diane alone sees a small golden eye tracking the party in the middle tower. Its identity and purpose remain unknown. This incident has its own investigation, [[The Golden Eye of Icarus]]; a connection to the later surveillance is possible but not established.

- **[[Session of Nat 20s]] (Session 17):** An unidentified caster places Silence on the party, which Weary dispels. The company suspects that something is watching or following them; the source and method of any observation are unknown.

- **[[Touching Kona's Wood]] (Session 44):** Isabelle finds no physical pursuer but learns that the party is being watched. The observer and means of surveillance remain unknown. The apparent disappearance of the presence upon entering Sun Home is another lead, not a proven explanation.

- **[[The Shadows Loom]] (Session 64; possible lead):** Ozzy and Thornwick feel watched during their forest watch in the Shadowfell. They suspect something knows they have entered the forest, but its identity and any connection to the Material Plane incidents remain unknown.

- **[[Telephone with Emily (Missed Session)]] (Session 71; possible lead):** BearCrest and Veldrin feel watched while descending the castle stairs. No observer or method is identified.

- **[[Campaigns/Sands of Desolation/Session Journal/Old Friends, New Allies|Old Friends, New Allies]] (Session 79):** The forest falls unnaturally quiet during the second watch. Weary casts Mordenkainen’s Private Sanctum, interrupting an active scrying effect with a sound like breaking glass. The observer is unidentified; no link to any known enemy is established.

The recurring observations warrant a shared investigation, but they do not establish that one person or faction is behind every incident. Identified observers, such as Narci's divination firefly in [[We Go Under Mourn]] (Session 63), are distinct unless further evidence connects them. Diane's own scrying on Thornwick's son in Session 13 is not incoming surveillance.

> [!note]- Supplemental player recollection (December 13, 2026)
> Mason estimates 90% certainty that the Session 5 golden eye was Gideon’s. Treat this as a strong suspicion, not established identification or evidence that Gideon was responsible for any later surveillance. See [[The Golden Eye of Icarus]] and [[Gideons Golden Eye Theory|the existing player theory]].

- **[[Campaigns/Sands of Desolation/Session Journal/All's Well That Ends Well|All's Well That Ends Well]] (Session 80):** Protective magic again interrupts an active scrying effect at the western border gate, the second consecutive night with a detected interruption. The observer remains unidentified.
- **[[Campaigns/Sands of Desolation/Session Journal/Penny in the Air...|Penny in the Air...]] (Session 81):** Weary recasts Mordenkainen's Private Sanctum; no sensor shatters on this occasion. This does not establish that surveillance has ended.

Boofie's report of a creature physically following the group is tracked in [[Who Is Following Veldrin]]. A connection with magical surveillance or Qhira's pursuer is possible but not established.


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

- [[Campaigns/Sands of Desolation/Session Journal/Old Friends, New Allies|Old Friends, New Allies]]
