---
type: Quest Board
date: 12-01-2025
campaign: Sands of Desolation
world: Astodan
banner: z_Assets/System/Quest Board.png
banner-x: 49
banner-y: 62
banner-height: 500
banner-fade: -25
---
### Main Quest (campaign-wide priority order) 
```dataviewjs
const current = dv.current();

const quests = dv.pages('"Campaigns"')
    .where(q =>
        q.type === "Quest" &&
        q.campaign === current.campaign &&
        String(q.status ?? "").toLowerCase() === "active"
    )
    .array()
    .sort((a, b) =>
        Number(a.priority ?? 999999) - Number(b.priority ?? 999999) ||
        Number(a.questNum ?? 999999) - Number(b.questNum ?? 999999)
    );

if (quests.length) {
    const mainQuest = quests[0];

    dv.paragraph(`![[${mainQuest.file.path}]]`);
} else {
    dv.paragraph("*No active quests found.*");
}
```
```button
name New Quest  
type command
action QuickAdd: Macro - New Quest
```
### Active
*Shared and unassigned active quests; party-specific objectives are listed below.*
```dataviewjs
const current = dv.current();

const priorityLabels = {
    0: "Initial Setup",
    1: "Time-Critical",
    2: "Important",
    3: "Scheduled",
    4: "Side Quest",
    5: "Neutral"
};

const quests = dv.pages('"Campaigns"')
    .where(q =>
        q.type === "Quest" &&
        q.campaign === current.campaign &&
        String(q.status ?? "").toLowerCase() === "active"
    )
    .array()
    .sort((a, b) =>
        Number(a.priority ?? 999999) - Number(b.priority ?? 999999) ||
        Number(a.questNum ?? 999999) - Number(b.questNum ?? 999999)
    );

const otherQuests = quests.slice(1);
const groups = ["Shadowfell", "Material Plane"];
function renderQuests(rows, emptyMessage) {
    if (!rows.length) { dv.paragraph(emptyMessage); return; }
    dv.table(
        ["Quest", "Quest #", "Priority", "Party", "Summary"],
        rows.map(q => [q.file.link, q.questNum ?? "-", priorityLabels[q.priority] ?? "Unknown", q.party ?? "-", q.summary ?? "-"])
    );
}
renderQuests(otherQuests.filter(q => !groups.includes(q.party)), "*No additional shared or unassigned active quests.*");
for (const group of groups) {
    dv.header(3, `${group} Quests`);
    if (quests[0]?.party === group) dv.paragraph("*The campaign main quest above is also assigned to this party.*");
    renderQuests(otherQuests.filter(q => q.party === group), "*No additional active quests for this party.*");
}
```

### Completed
```dataviewjs
const current = dv.current();

const priorityLabels = {
    0: "Initial Setup",
    1: "Time-Critical",
    2: "Important",
    3: "Scheduled",
    4: "Side Quest",
    5: "Neutral"
};

const quests = dv.pages('"Campaigns"')
    .where(q =>
        q.type === "Quest" &&
        q.campaign === current.campaign &&
        String(q.status ?? "").toLowerCase() === "completed"
    )
    .sort(q => Number(q.questNum ?? -1), "desc");

if (quests.length) {
    dv.table(
        ["Quest", "Quest #", "Priority", "Party", "Summary"],
        quests.map(q => [
            q.file.link,
            q.questNum ?? "-",
            priorityLabels[q.priority] ?? "Unknown",
            q.party ?? "—",
            q.summary ?? "-"
        ])
    );
} else {
    dv.paragraph("*No completed quests yet.*");
}
```
