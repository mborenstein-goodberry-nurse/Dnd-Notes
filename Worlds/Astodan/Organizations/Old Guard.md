---
type: Organization
date: 12-09-2026
world: Astodan
campaigns:
- Sands of Desolation
status: Active
statusAsOf: '[[Campaigns/Sands of Desolation/Session Journal/Old Friends, New Allies|Session 79]]'
attitude: Friendly
organizationType: Military
parentOrganization: null
relations: []
headquarters: '[[Griffin Empire]]'
leader: null
aliases: []
summary: Traditional paladin order loyal to Queen Isabel; protects outlying settlements and helps contain resistance as Griffin Home rebuilds.
image: null
tags: []
alignment: Unaligned
---
> [!fas-infobox] ✧ Organization Overview
>
> ```dataviewjs
> const p = dv.current();
> if (p.image) {
>     const imagePath = typeof p.image === "string"
>         ? p.image.replace(/^\[\[|\]\]$/g, "")
>         : p.image.path;
>     const imageFile = app.metadataCache.getFirstLinkpathDest(
>         imagePath, p.file.path
>     );
>     if (imageFile) {
>         dv.el("img", "", {
>             attr: {
>                 src: app.vault.getResourcePath(imageFile),
>                 style: "width:100%;height:auto;"
>             }
>         });
>     }
> }
> ```
>
> **Summary:** `VIEW[{summary}]`
>
> **Organization Type**
> `INPUT[inlineSelect(option(Guild), option(Government), option(Noble House), option(Military), option(Religious), option(Criminal), option(Political), option(Secret Society), option(Company), option(Adventuring Party), option(Other)):organizationType]`
>
> **Status**
> `INPUT[inlineSelect(option(Unknown), option(Active), option(Disbanded), option(Destroyed), option(Inactive)):status]`
>
> **Status As Of:** `=this.statusAsOf`
>
> **Attitude**
> `INPUT[inlineSelect(option(Unknown), option(Friendly), option(Neutral), option(Hostile), option(Complicated)):attitude]`
>
> **Parent Organization:**
> ```dataviewjs
> const p = dv.current();
> if (p.parentOrganization) {
>     dv.paragraph(p.parentOrganization);
> } else {
>     dv.paragraph("");
> }
> ```
>
> **Headquarters:**
> ```dataviewjs
> const p = dv.current();
> if (p.headquarters) {
>     dv.paragraph(p.headquarters);
> } else {
>     dv.paragraph("");
> }
> ```
>
> **Leader:**
> ```dataviewjs
> const p = dv.current();
> if (p.leader) {
>     dv.paragraph(p.leader);
> } else {
>     dv.paragraph("");
> }
> ```
>
> **Aliases:** `INPUT[inlineList:aliases]`



## Description

Traditional paladin order of the [[Griffin Empire]], loyal to [[Queen Isabel]] herself and represented by [[Garth]]. It upholds older traditions and continues to protect outer settlements as the [[Red Church]] gains influence in the inner ring. Its leadership and exact jurisdiction are not established.

## Purpose & Activities


Traditional paladin order of the [[Griffin Empire]]. [[Garth]] describes its displacement toward the outer settlements and continued protection there.

## Members & Leadership
```dataviewjs
const current = dv.current();

// Collect people from the world and associated campaigns.
const folders = [
    `Worlds/${current.world}/People`
];

for (const campaign of current.campaigns ?? []) {
    folders.push(`Campaigns/${campaign}/The Party`);
}

// Search all relevant folders, avoiding duplicate notes.
const people = new Map();

for (const folder of folders) {
    for (const person of dv.pages(`"${folder}"`)) {
        people.set(person.file.path, person);
    }
}

// Find people affiliated with this organization.
const members = [];

for (const person of people.values()) {
    for (const affiliation of person.affiliations ?? []) {
        const target = affiliation.organization;

        if (!target) continue;

        const matches =
            target.path === current.file.path ||
            String(target) === current.file.name ||
            String(target) === `[[${current.file.name}]]`;

        if (matches) {
            members.push({
                person: person.file.link,
                role: affiliation.role || "-",
                status: affiliation.status || "Unknown",
                certainty: affiliation.certainty || "Unknown"
            });
        }
    }
}

if (members.length) {
    members.sort((a, b) =>
        a.person.path.localeCompare(b.person.path)
    );

    dv.table(
        ["Person", "Role", "Status", "Certainty"],
        members.map(m => [
            m.person,
            m.role,
            m.status,
            m.certainty
        ])
    );
}
```


## Associated Places


- [[Griffin Empire]]

## Organization Relationships
```dataviewjs
const current = dv.current();

const children = dv.pages(`"Worlds/${current.world}/Organizations"`)
    .where(o =>
        o.type === "Organization" &&
        o.parentOrganization &&
        (
            o.parentOrganization.path === current.file.path ||
            String(o.parentOrganization) === current.file.name ||
            String(o.parentOrganization) === `[[${current.file.name}]]`
        )
    )
    .sort(o => o.file.name, "asc");

if (children.length) {
    dv.header(3, "Suborganizations");
    dv.list(children.map(o => o.file.link));
}
```
```dataviewjs
const current = dv.current();
const relations = current.relations ?? [];

if (relations.length) {
    dv.header(3, "Known Relationships");

    dv.table(
        ["Organization", "Relationship", "Certainty"],
        relations.map(r => [
            r.organization ?? "-",
            r.type ?? "Unknown",
            r.certainty ?? "Unknown"
        ])
    );
}
```
```dataviewjs
const current = dv.current();

const organizations = dv.pages(`"Worlds/${current.world}/Organizations"`)
    .where(o =>
        o.type === "Organization" &&
        o.file.path !== current.file.path
    );

const incoming = [];

for (const org of organizations) {
    for (const relation of org.relations ?? []) {
        const target = relation.organization;

        if (!target) continue;

        const matches =
            target.path === current.file.path ||
            String(target) === current.file.name ||
            String(target) === `[[${current.file.name}]]`;

        if (matches) {
            incoming.push({
                organization: org.file.link,
                type: relation.type ?? "Unknown",
                certainty: relation.certainty ?? "Unknown"
            });
        }
    }
}

if (incoming.length) {
    incoming.sort((a, b) =>
        a.organization.path.localeCompare(b.organization.path)
    );

    dv.header(3, "Referenced By");

    dv.table(
        ["Organization", "Their Relationship", "Certainty"],
        incoming.map(r => [
            r.organization,
            r.type,
            r.certainty
        ])
    );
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
        Array.from(q.organizations ?? [])
            .some(org => matchesLink(org, current))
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


```dataviewjs
const current = dv.current();

function matchesOrganization(value, sourcePath) {
    if (!value) return false;
    const raw = value.path ?? String(value)
        .trim().replace(/^!?\[\[/, "").replace(/\]\]$/, "").split("|")[0];
    const resolved = app.metadataCache.getFirstLinkpathDest(raw, sourcePath);
    return resolved?.path === current.file.path;
}

const mysteries = dv.pages('"Campaigns"')
    .where(m =>
        String(m.type ?? "").toLowerCase() === "mystery" &&
        m.world === current.world &&
        Array.from(m.organizations ?? [])
            .some(org => matchesOrganization(org, m.file.path))
    )
    .sort(m => m.file.name, "asc");

if (mysteries.length) {
    dv.header(2, "Related Mysteries");
    dv.table(
        ["Mystery", "Campaign", "Status"],
        mysteries.map(m => [
            m.file.link,
            m.campaign ?? "-",
            m.status ?? "Unknown"
        ])
    );
}
```

## Campaign History & Knowledge

- **[[All the Homies love Garth the Guild Guard]] (Session 58):** Traditional paladin order of the [[Griffin Empire]]. [[Garth]] describes its displacement toward the outer settlements and continued protection there.

- **[[Hit the Ground Running]] (Session 68):** Traditional guards are observed alongside red-insignia troops at the middle wall; tension between the forces is visible. Not every conventional guard is independently identified as a member of the Old Guard.

- **[[What Goes Up, Must Come Down]] (Session 70):** Queen Isabel rescued and loyal followers acknowledged; Garth recommended for commendation. No new chain of command established.

- **[[Campaigns/Sands of Desolation/Session Journal/Old Friends, New Allies|Session 79]]:** The order helps contain residual resistance as the capital rebuilds. Garth is not independently observed; no rank or specific new command is established.

## Additional Details

**Metadata scope:** [[Griffin Empire]] is the broad geographic base; no exact headquarters building is confirmed. The order’s allegiance to [[Queen Isabel]] herself is historical and established, but does not mean she personally directs its daily operations. Parent Organization is unset because a monarch is not a separate organization. Its operational leadership remains unknown.

[[Garth]] is a confirmed paladin/guard, and [[Captain Richard]] has a probable affiliation (not a confirmed rank within the order). The latter’s S80 border authority is an individual duty, not the wider order’s new checkpoint or verified command position.

