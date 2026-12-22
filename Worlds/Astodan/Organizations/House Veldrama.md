---
type: Organization
date: 12-06-2026
world: Astodan
campaigns:
- Sands of Desolation
status: Active
statusAsOf: '[[Campaigns/Sands of Desolation/Session Journal/The Meetings Keep Dragon On|The Meetings Keep Dragon On]]'
attitude: Friendly
organizationType: Noble House
parentOrganization: null
relations:
- organization: '[[Worlds/Astodan/Organizations/House Greymont|House Greymont]]'
  type: Political rivals
  certainty: Confirmed opposition; succession claims unresolved
headquarters: null
leader: null
aliases: []
summary: Noble house associated with Isabelle Veldrama and her restoration campaign.
image: null
tags: []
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

[[Campaigns/Sands of Desolation/The Party/Isabelle|Isabelle Veldrama]] bears the Veldrama name and house symbol. The house is associated with her former rule and campaign to reunite Sirvana, including her return to Sirvana in S79; no completed restoration or new formal leadership is established. Its membership, current formal leadership and surviving estates are not established.

Ben confirms the house existed before Isabelle’s reign. She was of modest means before her rise through Falatir’s attraction to her. Exact descent, marriage or legal mechanism of house membership and its founding date remain unknown. *Source: [[2026-12-10 Batch 21 Supplemental Clarifications]].*

## Purpose & Activities

In [[Campaigns/Sands of Desolation/Session Journal/Touching Kona's Wood|Touching Kona's Wood]] (Session 44), Kona creates 200 pamphlets bearing Isabelle’s house symbol and the slogan “Vive Veldrama!” to support her claim. The party delays distribution. See [[Campaigns/Sands of Desolation/Quest Board/Reunite the Kingdom of Sirvana|Reunite the Kingdom of Sirvana]].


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

- [[Worlds/Astodan/Places/Sirvanna|Sirvana]] — historical political association; headquarters unknown.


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


- **[[Campaigns/Sands of Desolation/Session Journal/Touching Kona's Wood|Touching Kona's Wood]] (Session 44):** Kona prepares pamphlets bearing the house symbol and slogan “Vive Veldrama!”
- **[[Campaigns/Sands of Desolation/Session Journal/The Meetings Keep Dragon On|The Meetings Keep Dragon On]] (Session 45):** Isabelle revises the pamphlets and seeks support at the summit; her supporters aim to unseat Sylas. Current formal leadership and other members remain unknown.

- **[[Perserverance]] (Session 46):** The reunification treaty signed by the assembled delegations and Isabelle in Session 45 survives the attack. [[Giles McCreedy]] later holds the agreement; this does not implement the new government.

- **[[Old Friends, New Allies]] (Session 79):** Isabelle returns to Sirvana to attend to the kingdom’s turmoil. Her intended Syndicalist Republic is not established as an implemented government; formal house leadership and other surviving members remain unconfirmed.

## Additional Details


> [!warning]- ✧ Out-of-Character Knowledge
>
