---
aliases: games
banner_y: 1
banner: z_Assets/System/Sunset Banner.png
cssclasses:
session-hero: false
---
# [[Campaign Index]]

_📖 [[z_Documentation/The Archivist's Handbook|The Archivist's Handbook]] · Instructions & workflows_ 
## List of current campaigns
```button
name Add New Campaign
type command
action QuickAdd: Macro - New Campaign
```
```dataviewjs
const statusOrder = {
    "active": 0,
    "coming soon": 1,
    "on hold": 2,
    "completed": 3,
    "cancelled": 4
};

const sessions = dv.pages('"Campaigns"')
    .where(p => p.type === "Session Journal");

function getCampaignSessions(campaign) {
    const folder = `Campaigns/${campaign.campaign}/`;

    return sessions
        .where(s => s.file.path.startsWith(folder))
        .array();
}

function getLatestSessionDate(campaign) {
    return getCampaignSessions(campaign)
        .reduce((latest, session) => {
            const raw = session.sessionDate ??
                session.date ??
                session.file.day;

            if (!raw) return latest;

            // Handle MM-DD-YYYY dates
            const match = String(raw).trim()
                .match(/^(\d{1,2})-(\d{1,2})-(\d{4})$/);

            if (match) {
                const [, month, day, year] = match;
                return Math.max(latest, Date.UTC(
                    Number(year),
                    Number(month) - 1,
                    Number(day)
                ));
            }

            // Handle standard Dataview dates
            const date = dv.date(raw);
            return Math.max(latest, date?.toMillis() || 0);
        }, 0);
}

function getNumOfGames(campaign) {
    return getCampaignSessions(campaign)
        .reduce((highest, session) => {
            const num = Number(session.sessionNum);

            return Number.isInteger(num) && num > highest
                ? num
                : highest;
        }, 0);
}

const campaigns = dv.pages('"Campaigns"')
    .where(p => p.type === "Campaign")
    .array()
    .sort((a, b) => {
        const statusA = String(a.status ?? "").trim().toLowerCase();
        const statusB = String(b.status ?? "").trim().toLowerCase();

        const priorityA = statusOrder[statusA] ?? 99;
        const priorityB = statusOrder[statusB] ?? 99;

        if (priorityA !== priorityB)
            return priorityA - priorityB;

        if (statusA === "completed" && statusB === "completed") {
            return getLatestSessionDate(b) - getLatestSessionDate(a) ||
                a.file.name.localeCompare(b.file.name);
        }

        return a.file.name.localeCompare(b.file.name);
    });

dv.table(
    ["Campaign", "System", "Sessions", "Role", "Status"],
    campaigns.map(c => [
        c.file.link,
        c.system ?? "-",
        getNumOfGames(c),
        c.role ?? "-",
        c.status ?? "-"
    ])
);
```
