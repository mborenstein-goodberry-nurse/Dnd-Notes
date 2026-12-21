---
type: Organization
date: 04-30-2026
world: Astodan
summary: Specialist crafting guild historically founded by Drax and Thrax; the party was banned S38, present leadership uncertain.
status: Active
attitude: Complicated
alignment: Unaligned
tags: []
campaigns:
- Sands of Desolation
organizationType: Guild
statusAsOf: '[[Campaigns/Sands of Desolation/Session Journal/Burn that shit|Burn that shit]]'
parentOrganization: null
relations: []
headquarters: '[[Anvil''s Flame]]'
leader: null
aliases: []
image: null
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

A respected specialist-crafting guild in [[Anvil's Flame]], within the [[Dwarven Forge]], with a guild hall also encountered in Sirvana. [[Drax]] and [[Thrax]] were introduced as its founders in Session 7. They described longstanding ties with Queen Isabel and the Griffin Empire. Their cooperation with the party was initially conditional on recovering guild equipment and opposing raiders. The guild later banned the party in Session 38. The founders’ retrospective identification in the two-headed dragon attack at Helm does not establish the involvement of the guild as a whole, its dissolution, or its current leaders.

## Purpose & Activities

- Builds and studies exceptional arms, armor, and magical or mechanical objects. During [[Campaigns/Sands of Desolation/Session Journal/Cave Divers be Like|Session 7]], Drax identified the recovered hemisphere as extraordinarily old, plated its gripping surface for safe carriage, and returned it to the adventurers. **The guild did not keep the artifact.**
- Raids by [[The Wanderer's Guide to the Multiverse/Races/Duergar|duergar]] have disrupted mines, shipments, and research equipment. The founders suspect an outside collaborator; the raiders' banner resembles the mark Thornwick attributes to Baba Eris Whitewood.
- In return for help recovering stolen equipment and opposing the raiders, the founders offered to assist with a deeper hemisphere investigation. By [[Campaigns/Sands of Desolation/Session Journal/Falatir's Sacrifice|Session 9]], the stolen equipment had reportedly been recovered. In S11 the founders accept the expedition's success and reward the party; precise physical handover of every item is not independently documented.
- Drax accepted **300 gp** for three commissioned equipment enhancements in Session 7. Completion and collection were not verified in the Session 7 evidence. The player subsequently confirmed both enchantments **were completed by the end of Session 12**; their precise handoff scene remains unknown.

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

- [[Worlds/Astodan/Places/Anvil's Flame|Anvil's Flame]] — headquarters.
- [[Worlds/Astodan/Places/Sirvanna|Sirvanna]] — a local headquarters and large workshop visited in Sessions 36–38, apparently intended primarily for Drax and Thrax rather than a large guild membership; Wiley confirms the guild hall was in one of the southern settlements of the main empire; exact settlement remains unconfirmed.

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
        String(q.status ?? "").trim().toLowerCase() !== "undiscovered" &&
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


- **[[Cave Divers be Like]] (Session 7):** The group meets Drax and Thrax at the Anvil’s Flame guild compound. The founders examine and return Gideon’s hemisphere, commission equipment enhancements, and request help recovering stolen equipment and opposing the raids.

- **[[Falatir's Sacrifice]] (Session 9):** The stolen mining equipment is reported recovered during the expedition; this is not an earlier confirmed guild-hall return.

- **[[Amorphous Dreams|Session 11]]:** Awarded seven 500 gp bags to the company following the raiders' defeat and recovery of stolen equipment. Drax identified Gideon's hemisphere as a portion of an ancient rejuvenation engine. The brothers also helped modify Thornwick's axe. Isabelle commissioned a steel defender for 500 gp, delivered in Session 12.
- **[[We Meet the Fox|Session 12]]:** The founders investigated **five missing rings**. Three were recovered and two remained missing. An earlier source attributes their taking to Arthur/Damien without independent confirmation in the available recordings; do not treat that attribution as fact. Guild relations continued after the incident.

- **[[Campaigns/Sands of Desolation/Session Journal/Death of a Wanderer|Death of a Wanderer]] (Session 36):** Thrax escorts the party to a guild hall in Sirvana following the library fire. No change to headquarters established.

- **[[Campaigns/Sands of Desolation/Session Journal/Duality of Mason|Duality of Mason]] (Session 37):** The Sirvana guild hall incorporates magic-dampening materials. Thrax requests a delivery and receives necromancy-associated alloy; intended use unknown.

- **[[Campaigns/Sands of Desolation/Session Journal/Burn that shit|Burn that shit]] (Session 38):** Thrax bans the company from the guild after the riot and reports a theft.

- **[[Perserverance]] (Session 46):** The founders are retrospectively identified as constituents of [[Cerax]], the twin-headed dragon that attacks the Helm summit. This is an encounter with the founders, not a confirmed guild operation or subsequent visit to a guild hall. Current leadership and institutional involvement remain unknown.

## Additional Details


> [!warning]- ✧ Out-of-Character Knowledge
>

**Leadership checkpoint:** Drax and Thrax are confirmed historical founders; their personal standing and the guild’s present leadership after the Session 46 Helm attack are unknown. The guild itself was last documented operating at S38; the founders’ later conduct does not establish collective participation or complicity. Founder affiliations retain the historical role with current status Unknown.
