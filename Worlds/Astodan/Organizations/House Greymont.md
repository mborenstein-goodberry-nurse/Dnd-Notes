---
type: Organization
date: 11-30-2026
world: Astodan
campaigns:
- Sands of Desolation
status: Active
statusAsOf: '[[Campaigns/Sands of Desolation/Session Journal/The Meetings Keep Dragon On|The Meetings Keep Dragon On]]'
attitude: Hostile
organizationType: Noble House
parentOrganization: null
relations:
- organization: '[[Worlds/Astodan/Organizations/House Waveland|House Waveland]]'
  type: Funded city charter
  certainty: Reported by Omnomicon
- organization: '[[Worlds/Astodan/Organizations/House Veldrama|House Veldrama]]'
  type: Political rivals
  certainty: Confirmed opposition; succession claims unresolved
headquarters: null
leader: '[[Worlds/Astodan/People/Sylas|Sylas]]'
aliases: []
summary: Noble house last established ruling Sirvana Proper under Sylas; opposed by Isabelle’s restoration effort.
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

The noble house last established ruling [[Worlds/Astodan/Places/Sirvanna Proper|Sirvanna Proper]], reported as the current rulers of Sirvana in the party’s earlier accounts, succeeding [[Worlds/Astodan/Organizations/House Belladonna|House Belladonna]]. The Greymonts reportedly practice unusual rituals based on status. Their precise nature and the circumstances of the change in rule are unresolved.

The party’s conflict with the Greymonts escalates at the royal ball, where [[Campaigns/Sands of Desolation/The Party/Thornwick|Thornwick]] is captured. [[Worlds/Astodan/People/Sylas|Sylas]] is the confirmed head of the house and last established reigning king of Sirvana Proper (Session 43; DM clarification). The leadership field is not confirmation he remained on the throne after the summit. The party explicitly proposes unseating him at the Helm summit. [[Campaigns/Sands of Desolation/The Party/Isabelle|Isabelle]] and her supporters challenge the Greymonts’ rule; the pamphlets accuse them of taking her throne wrongfully, a political claim rather than independently verified history.

## Purpose & Activities

Last established exercising ruling authority over the central kingdom; its reported status-based rituals are not understood. Greymont forces capture Thornwick following the royal ball. The house funded the charter of [[Worlds/Astodan/Organizations/House Waveland|House Waveland]], according to the Omnomicon, without a known alliance or obligation of fealty. Opposition to the Greymont rule is central to [[Campaigns/Sands of Desolation/Quest Board/Reunite the Kingdom of Sirvana|Reunite the Kingdom of Sirvana]].

## Members & Leadership

- [[Worlds/Astodan/People/Sylas|Sylas]] — confirmed head of house and last established reigning king of Sirvana Proper. His Oni form is witnessed during the rescue at [[Worlds/Astodan/Places/The Pit|The Pit]] in Session 43.
- Other members, command structure and headquarters are not identified.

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

- [[Worlds/Astodan/Places/Sirvanna Proper|Sirvanna Proper]] — central seat of ruling authority; exact headquarters unknown.
- [[Worlds/Astodan/Places/Sirvanna|Sirvanna]] — broader historical realm.
- [[Worlds/Astodan/Places/Waveland|Waveland]] — charter funded by the house; no established vassal relationship.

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

- **[[Campaigns/Sands of Desolation/Session Journal/Into Sirvana|Into Sirvana]] (Session 35):** The party learns the Greymonts currently rule Sirvana, succeeding the Belladonnas. Their alleged status-based rituals are reported in Zach’s notes; nature and historical circumstances remain unknown.

- **[[Campaigns/Sands of Desolation/Session Journal/Highlander Rules|Highlander Rules]] (Session 40):** Thornwick attacks the Greymonts during the royal ball conflict and is captured.
- **[[Campaigns/Sands of Desolation/Session Journal/We Invent Consent|We Invent Consent]] (Session 42):** Thornwick’s captivity is reported; Kris suspects the king in the loss of nine years, without confirmation.
- **[[Campaigns/Sands of Desolation/Session Journal/We Forget Consent|We Forget Consent]] (Session 43):** Thornwick is rescued; Sylas’s Oni form is revealed to the party.
- **[[Campaigns/Sands of Desolation/Session Journal/Touching Kona's Wood|Touching Kona's Wood]] (Session 44):** The Omnomicon reports funding of Waveland’s charter but no fealty or known alliance. Kona’s pamphlets accuse the Greymonts of wrongfully taking Isabelle’s throne.
- **[[Campaigns/Sands of Desolation/Session Journal/The Meetings Keep Dragon On|The Meetings Keep Dragon On]] (Session 45):** The party proposes unseating Sylas at the summit. The house’s status after the dragon attack is not independently established.

- **[[Perserverance]] (Session 46):** The summit attack continues after the assembled delegations signed the reunification agreement in Session 45. Sylas’s attendance, assent, deposition or the house’s role in the events are not confirmed.

- **[[Old Friends, New Allies]] (Session 79):** Isabelle retires from adventuring and returns to Sirvana to attend to its turmoil. This does not establish the Greymonts’ removal or the restoration of a central government.

## Additional Details
