---
type: Mystery
date: 12-14-2026
campaign: Sands of Desolation
world: Astodan
status: 'Partially Answered'
summary: 'Embedded Death Gems have been observed controlling undead and releasing trapped souls when broken; laboratory death crystals serve security functions. Their equivalence, soul-binding process, and relationship to other Necropolis apparatus remain uncertain.'
people:
- '[[Grayson]]'
- '[[Diane]]'
- '[[Qhira]]'
- '[[Veldrin]]'
- '[[Phoebe]]'
- '[[Xerac]]'
- '[[Hisirdoux]]'
- '[[Weary]]'
organizations: []
places:
- '[[Hallowed Bastion]]'
firstSeen: '[[Campaigns/Sands of Desolation/Session Journal/The Scales Tip|The Scales Tip]]'
lastSeen: '[[Experimental Gloryholes]]'
aliases: []
tags: []
---
# [[The Necropolis Death Gems]]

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

- **[[Campaigns/Sands of Desolation/Session Journal/The Scales Tip|The Scales Tip]] (Session 85):** Arcana identifies embedded Death Gems and Danse Macabre circles. An average Death Gem can store several spells of approximately 4th–6th level; exact capacity and retrieval mechanics remain unknown. Grayson enters the first circle and is ordered to return to the arena; breaking the first gem ends the control and releases souls. The second gem releases further souls, which resist Grayson's consumption and burn him with radiant damage. Diane identifies their destination as Elysium. No fragments are known collected.
- The source of the holy souls, how they are bound, the full scope of the apparatus and its connection to other Necropolis crystals or global spires are unknown. The much larger inaccessible purple crystals seen in [[Campaigns/Sands of Desolation/Session Journal/Anyone and Everyone|Anyone and Everyone]] are a possible comparison only, not confirmed to be the same devices.

- **[[Mother's Wrath]] (Session 88):** The arena priest gathers the souls of 50 ethereal skeletons to revive a fallen beast. The effect is not treated as a spell. This is another observed use of souls within the Necropolis; no connection to the Death Gems, the spires or Phoebe’s own gems is established.

- **[[Experimental Gloryholes]] (Session 90):** The Level 4 disinfection chamber uses death crystals to attack unauthorized entrants; Grayson’s former permission has been revoked. Hisirdoux crosses using an Undercommon incantation learned for the chamber. Weary destroys a crystal by discharging stored surge energy through Counterspell and the others destroy the remaining crystals. No souls are reported released and no crystal is known collected. Whether these are equivalent to the earlier Death Gems or Phoebe’s gems is unconfirmed. Nearby statues store corrupted faith for rituals and experimentation; a connection to the crystals is not established.

- **[[Campaigns/Sands of Desolation/Session Journal/Lich, Please|Lich, Please]] (Session 91):** The four throne-room crystals are found to contain elemental magic; Grayson collects [[Necropolis Elemental Crystal Fragment]] after breaking one. This is a distinct comparison, not a confirmed Death Gem fragment. Connection to earlier control gems, security crystals and Phoebe’s gems remains unverified.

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

- [[Full Soul Gem]] and [[Free the Souls in Phoebe’s Gems]] — distinct items and an open rescue objective; the Necropolis crystals are only a possible lead. No Death Gem acquisition, crystal fragment collection or successful procedure is established through S90. The S91 elemental fragment is a distinct comparison; it is not confirmed as a Death Gem or as equivalent to Phoebe’s gems. See [[Necropolis Elemental Crystal Fragment]].

- [[Death Gem]]
- [[The Emptying Necropolis]]
- [[Xerac's Iterations]]
- [[The Necropolis Experiments]]
