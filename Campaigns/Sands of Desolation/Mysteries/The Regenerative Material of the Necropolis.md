---
type: Mystery
date: 12-14-2026
campaign: Sands of Desolation
world: Astodan
status: 'Partially Answered'
summary: 'The stone draws on undead regenerative rebirth and repairs only connected material of the same type and origin. The forge’s exact arcane inputs, how the infusion ritual can be reproduced, what the damaged scroll lost and how the alloy or weapon applications work remain open.'
people:
- '[[Qhira]]'
- '[[Weary]]'
- '[[Everyone]]'
- '[[Grayson]]'
organizations: []
places:
- '[[Hallowed Bastion]]'
firstSeen: '[[Part of the Ship, Part of the Crew]]'
lastSeen: '[[Krack a Lackin]]'
aliases: []
tags: []
---
# [[The Regenerative Material of the Necropolis]]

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

- **[[Part of the Ship, Part of the Crew]] (Session 86):** Qhira and Weary investigate self-repairing stone. Qhira samples the containment metal, which does not visibly regenerate; Everyone identifies the forge as its source. Damaging a post opens the magical barrier.
- **[[Dying for Pie]] (Session 87):** Qhira reaches the forge and Great Pit, finds warm metal and apparently nonmagical tools. The table recalls that Qhira and Weary each possess half the regenerative brick. Everyone promises an explanation in exchange for her return to the group.
- **[[Mother's Wrath]] (Session 88):** Qhira asks for the promised explanation; the conversation is deferred to next session. No production method or weapon application has been established.

- **[[Krack a Lackin]] (Session 89):** A **26 check** identifies necrotic means drawing on undead regenerative rebirth. Regeneration is limited to connected material of the same type and origin. Detached samples cannot regenerate independently. At the forge, Qhira obtains the [[Necrotic Infusion Hammer]] and [[Necrotic Infusion Scroll]]; the tools must be used together, only the hammer requires attunement, and the scroll held **15 charges** at discovery with **1d12** regained at dawn; current charges are unverified. Activation destroys the samples and erases some text apparently concerning greater undead aberrations. Suitable dead or infused material, a ritual setup and substantial magic are required; full procedure and independent reproduction remain unknown. The containment alloy is not established as regenerative. Qhira’s practical objective is tracked in [[Develop a Necrotic Weapon Module]].

> [!warning]- December 16, 2026 — player clarification
> The undead kraken contributed something arcane to the infusion forge in addition to water supplied by the aquarium, according to Mason’s clarification. The type of energy or material, delivery method, exact role in the ritual, whether the kraken was necessary and what losing it means for future use are unknown. No exact new mechanism or quest progress is established. [[Reconstruction/Sands of Desolation/Production Supplemental Updates/2026-12-15 - Production Supplemental Update|December 15 Production supplemental update]].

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

- [[Hallowed Bastion]]
- [[Defeat the Necropolis]]
- [[Develop a Necrotic Weapon Module]]
