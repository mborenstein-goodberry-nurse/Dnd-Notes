---
type: Organization
date: 12-03-2026
world: Astodan
campaigns:
- Sands of Desolation
status: Disbanded
statusAsOf: null
attitude: Unknown
organizationType: Adventuring Party
parentOrganization: null
relations: []
headquarters: null
leader: null
aliases: []
summary: Pre-Equalizer War adventuring party; disbanded before the war, original purpose unknown.
image: '[[z_Assets/Sands of Desolation/Arcana Unleashed Painting.png]]'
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
> **Status As Of:** `VIEW[{statusAsOf}]`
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



## Description

In Session 52, [[Worlds/Astodan/People/Narci|Narci]] describes [[Worlds/Astodan/People/Sylas|Sylas]] as a scientist, armorer, mechanic and supplier for the old adventuring party. This establishes a historical association, not formal party membership.


An adventuring party that existed and disbanded before the [[Equalizer War]], represented in a historical painting encountered at the royal ball. A retrospective dating clue places the war roughly a millennium before the present, raising the unresolved question of how former members or their influence persist today. The exact chronology and individual fates remain uncertain.

Historical roster check (Batch 27): Mason confirms **Thrax**, not Drax, was a member. This corroborates the existing retrospective identification, not a new in-character revelation.

## Purpose & Activities

Wiley confirms the group was an adventuring party before the war. Its purpose, founding date and activities remain unknown. Retrospective lore establishes that the party disbanded before the war; the cause is not known.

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

No associated places or headquarters are established for the organization itself.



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


## Campaign History & Knowledge


- **[[Campaigns/Sands of Desolation/Session Journal/Highlander Rules|Highlander Rules]] (Session 40):** The company sees the [[Campaigns/Sands of Desolation/Other/Painting - Arcana Unleashed|portrait]]. The portrait depicts Thrax, Karnet, the Pirate King and Godric Griffith, correcting the handwritten misidentifications.


- **[[Campaigns/Sands of Desolation/Session Journal/Lore Galore|Lore Galore]] (Session 52):** Narci names the old party in connection with Sylas (A12 01:55–01:56). A **History check of 23** recalls the portrait in his home. Isabelle asks whether its members arranged her death; Narci recounts her mentor’s account of interrupted peace talks and fragmentation of the kingdom, but does not identify the assassin or confirm who commissioned the killing (A12 01:58–02:00).

## Additional Details

> [!info]- ✧ Historical member portraits
> Individual artwork depicts the members at the time of the historical painting, not necessarily their present-day appearances. The roster and artwork assignments draw on retrospective evidence.
>
> **[[Worlds/Astodan/People/Godric Griffith|Godric Griffith]]**
> ![[z_Assets/Sands of Desolation/Godric Griffith (Arcana Unleashed).png|240]]
>
> **[[Worlds/Astodan/People/Graves Hellborne|Graves Hellborne]]**
> ![[z_Assets/Sands of Desolation/Graves Hellborne (Arcana Unleashed).png|240]]
>
> **[[Worlds/Astodan/People/Thrax|Thrax]]**
> ![[z_Assets/Sands of Desolation/Thrax (Arcana Unleashed).png|240]]
>
> **[[Worlds/Astodan/People/Zayn Elrash|Zayn Elrash]]**
> ![[z_Assets/Sands of Desolation/Zayn Elrash (Arcana Unleashed).png|240]]
>
> **[[Worlds/Astodan/People/Karnet|Karnet]]** — individual reference supplied December 2026; its historical period is not established. See his profile.

> [!warning]- ✧ Out-of-Character Knowledge
> Retrospective roster: [[Worlds/Astodan/People/Graves Hellborne|Graves Hellborne]], [[Worlds/Astodan/People/Godric Griffith|Godric Griffith]], [[Worlds/Astodan/People/Zayn Elrash|Zayn Elrash]], [[Worlds/Astodan/People/Karnet|Karnet]]; [[Worlds/Astodan/People/Thrax|Thrax]] was the original fifth member (Wiley). See [[Reconstruction/Sands of Desolation/Batch Records/Batch 12 - Reconstruction Record#Source 05|supplemental evidence]]. The five corroborated historical affiliations populate the member table; this does not establish present-day membership or what the party recognized in Session 40.

> [!warning]- ✧ Batch 19 retrospective evidence
> Full five-member portrait supplied by Mason on December 10, 2026. One member left and the party broke up before the Equalizer War; the departing member and causal sequence are unknown. Wiley and Emily encouraged asking what the party’s original purpose was. This is an OOC hint, not a revealed answer or evidence of what the party knew at Session 65. Original incomplete portrait is retained in [[Painting - Arcana Unleashed]].

> [!warning]- Private evidence — [[The Unforgetting]]
> Soren sees Graves, Zayn, Karnet, Godric and a fifth figure (called Drax in the September report) present at a procedure in which two souls entered Xander’s body. Emily identifies the group as Arcana Unleashed. The historical roster remains Thrax as original fifth member; this scene’s identity and date remain unresolved. Emily theorizes the procedure contributed to the group’s dissolution; neither purpose nor causal connection is confirmed. See [[Trio Origin Theory]]. December 3 exchange reviewed in Batch 27; later evidence confirms red Soren and green Damien entered Xander’s body, and no blue soul.

## Related Mysteries

- [[The Purpose of Arcana Unleashed]]
- [[The Longevity of Arcana Unleashed]]
- [[Godric Griffith's Ascension]]

> [!warning]- Stage 2 — restricted supplemental evidence
> Emily’s May 13, 2026 recollection named Drax and suggested an event within the group caused its breakup; her December 3 account tentatively names Thrax. Wiley’s December 4–5 clarification and Mason’s December 14 confirmation supersede the earlier conflicting roster: Thrax is the original historical member, not Drax as a sixth member. Exact identity of the person in Soren’s vision and the causal relationship to the group’s dissolution remain unresolved. Preserve the original source dialogue and artwork.

**Historical membership standard:** The five corroborated members are Godric Griffith, Graves Hellborne, Thrax, Karnet and Zayn Elrash. The party disbanded before the Equalizer War; the four profiles reviewed in Pass 3 now record Former historical membership, not current allegiance. Godric’s profile is queued for Pass 4. Sylas supplied and supported the group but is not established as a formal core member; Drax is not an additional member on the retrospective evidence. Full roster recognition during S40 and the fifth figure’s identity in Soren’s private vision remain distinct questions.
