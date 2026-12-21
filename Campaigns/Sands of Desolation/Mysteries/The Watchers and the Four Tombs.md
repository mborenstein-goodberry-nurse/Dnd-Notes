---
type: Mystery
date: 12-14-2026
campaign: Sands of Desolation
world: Astodan
status: 'Partially Answered'
summary: 'Anyone and Everyone siphon party healing to sustain the false lich; Anyone reports Xerac created it from multiple individuals. Both resemble modified wisps. The full assignment, concealed forms, expectation of the party, four tombs and fate after extinguishing remain uncertain.'
people:
- '[[Anyone]]'
- '[[Everyone]]'
- '[[Diane]]'
- '[[Grayson]]'
- '[[Xerac]]'
- '[[Veldrin]]'
organizations: []
places:
- '[[Hallowed Bastion]]'
firstSeen: '[[Campaigns/Sands of Desolation/Session Journal/Anyone and Everyone|Anyone and Everyone]]'
lastSeen: '[[Lich, Please]]'
aliases: []
tags: []
---
# [[The Watchers and the Four Tombs]]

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

- **[[Campaigns/Sands of Desolation/Session Journal/Anyone and Everyone|Anyone and Everyone]] (Session 84):** Two unusual orbs identify themselves as watchers. Everyone glows when Diane heals someone; whether healing actually transfers is unknown. Anyone is associated with four labelled tombs (Heart, Mind, Body, Soul). Both have unusually substantial life force and say they expected the party. Grayson remembers their names but did not see Xerac create or experiment on them. The group speculates that the tombs might contain parts of an amalgamation; contents were not inspected.
- **[[Campaigns/Sands of Desolation/Session Journal/The Scales Tip|The Scales Tip]] (Session 85):** Both appear beyond the trapped bridge, greet Phoebe and Veldrin as expected arrivals and indicate the descending stairs. Their loyalty, purpose and knowledge remain unknown.

- **[[Part of the Ship, Part of the Crew]] (Session 86):** Hisirdoux identifies Anyone as an unusual greater undead in will-o'-wisp form. Anyone says Xerac made them from many individuals and that fulfilling their role may free part of them. Whether Everyone has the same origin and whether the four tombs are related remain unknown.
- **[[Dying for Pie]] (Session 87):** Anyone says they listen and their master listens through them. A natural 20 Insight check finds no deception in their claim not to know Leshy’s location. Everyone guides Qhira and offers information about the forge; neither watcher’s complete purpose is established.

- **[[Krack a Lackin]] (Session 89):** Grayson’s **Arcana check of 18** identifies the pair as resembling modified will-o’-wisps. This does not establish Everyone’s precise creature type or that its creation shares Anyone’s reported mechanism. They move away during the flooding and reappear at the staircase. Everyone reports that the master knows the infusion process and is present in the dungeon.
- **[[Experimental Gloryholes]] (Session 90):** Veldrin touches Everyone and withdraws an injured finger marked with tiny bites. The shimmering concealment fades for Veldrin specifically, revealing a body covered in tiny teeth; the other characters’ view is not established. Anyone describes the experiments as altering life, without giving their individual purposes. The four tombs and the watchers’ exact roles remain unexplained.

> [!note]- OOC — Healing observations (Session 90)
> Mason confirms that Wiley has been counting the HP Diane heals while Everyone observes. In Session 90 the DM explicitly asks for Diane's healing amount, corrected to **74 HP**. The table connects the question to earlier healing observations; the cumulative total, whether Everyone receives any healing, and the purpose of the tracking were not established at that checkpoint. S91 later establishes the pair’s transfer of 292 HP to the false lich, not either watcher’s individual HP.

- **[[Campaigns/Sands of Desolation/Session Journal/Lich, Please|Lich, Please]] (Session 91):** Anyone and Everyone siphon the party’s accumulated healing energy and replenish the false lich, **292 HP** in total. Anyone’s telepathic contact produces myriad screaming voices; the watchers extinguish after the copy’s defeat. The healing role is now established, not the nature of the four tombs or ultimate fate.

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

- [[The Emptying Necropolis]]
- [[The Necropolis Death Gems]]
- [[The Necropolis Experiments]]
