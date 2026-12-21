---
type: Mystery
date: 11-08-2026
campaign: Sands of Desolation
world: Astodan
status: Unresolved
summary: Why did Thornwick recognize the iron token associated with the Fox, and what does it signify?
people:
- '[[Falatir]]'
- '[[Thornwick]]'
- '[[The Fox]]'
organizations: []
places: []
firstSeen: '[[A Second Session has Hit the Towers|Session 6]]'
lastSeen: "[[Campaigns/Sands of Desolation/Session Journal/A Second Session has Hit the Towers|A Second Session has Hit the Towers]]"
aliases: []
tags: []
---

# [[The Fox's Token]]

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

- **Session 6 (private to Falatir):** [[The Fox]] set down an iron token that Falatir appeared to recognize. The Fox's conversation concerned Falatir's search and the two shards; no full explanation of the token was given.
- **Session 6 (later watch):** [[Thornwick]] found an **imprint resembling the token** near the cave entrance. It felt familiar from his past, and brought a sense of sorrow, but he could not explain why.
- Whether these two impressions are identical, and what Thornwick's response means, are **unresolved**. These were separate, private experiences, not automatically shared with the group.

- **Later possible comparisons, not proven identifications:** In [[Campaigns/Sands of Desolation/Session Journal/Cave Divers be Like|Session 7]], Arthur and Thornwick discussed a separate hag-associated tooth/iron coinlike object, possibly linked to communication with Baba Eris Whitewood. In [[Campaigns/Sands of Desolation/Session Journal/Falatir's Sacrifice|Session 9]], suspicion surrounded another concealed coin attributed to Falatir. **The surviving evidence establishes no identity or connection among these three references.** The token's original discovery remains in Session 6. The later Fox-associated coin clue in Session 13 is tracked as a possible comparative lead, not proof that the objects are identical. The original token has no further direct discovery after Session 6.

- **[[Campaigns/Sands of Desolation/Session Journal/Session of Nat 20s|Session of Nat 20s]] — Additional coin, identity unproven:** The Fox gave Jonks a coin. The purpose and effect were not recorded. There is **no evidence** that this is the iron token from Session 6, Grayson’s coin, the hag-associated object, or Falatir’s concealed coin. This is tracked for possible later comparison without changing the original token’s `lastSeen`.

- **Comparative evidence — [[Campaigns/Sands of Desolation/Session Journal/Lore Galore|Lore Galore]] (Session 52):** Narci identifies the Fox as a maker of cursed coins. Five newly encountered coins produce possessiveness and injury when relinquished; see [[Campaigns/Sands of Desolation/Other/The Fox's Cursed Coins|The Fox's Cursed Coins]]. No identification of this mystery’s original object is established, so its original lastSeen and status are retained. See also [[Campaigns/Sands of Desolation/Mysteries/The Fox's Rise to Power|The Fox's Rise to Power]].

- **[[Campaigns/Sands of Desolation/Session Journal/Lich, Please|Lich, Please]] (Session 91):** Grayson loses his Fox-associated coins when he enters Hostility’s direct service. This is comparative evidence, not identification of the original token or confirmation of shared coin effects.

> [!warning]- Session 91 supplemental evidence (OOC)
> DM explicitly confirms Weary’s current mysterious coins are not the Fox’s coins; possible similarity to Phoebe’s other coins is tentative, and no link to her soul gems established.
>
> *Source: [[Reconstruction/Sands of Desolation/Live Session Records/Session 91 - Reconstruction Record|Session 91 reconstruction record]].*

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

- [[A Second Session has Hit the Towers]] — Session 6, both private encounters.
- [[Campaigns/Sands of Desolation/Session Journal/Cave Divers be Like|Session 7]] and [[Campaigns/Sands of Desolation/Session Journal/Falatir's Sacrifice|Session 9]] — *separate* objects that might invite later comparison; no equivalence established.
- [[Campaigns/Sands of Desolation/Session Journal/We find Thornwick's Son|Session 13]] — the Fox's presence is associated with Thornwick's mask and a coin carried by Grayson. Thornwick privately senses the presence in his mask and Grayson’s coin; he does not share it with Grayson or the other companions in that encounter. The player believes the coins may be related, but the recording does **not** confirm they are the same object as the earlier token. Preserve this as a lead rather than merging the mysteries.

**Associated people:** [[The Fox]] (carried the token), [[Falatir]], and [[Thornwick]] (distinct private connections).

> [!warning]- Out-of-Character / Reconstruction Provenance
> Session 6 journal reconstructed from recordings B09/B10 and original notes. The Fox's earlier-campaign history (including Waffles) is retrospective/OOC and does **not** independently explain Thornwick's recognition or establish a new party-wide disclosure. Do not infer compulsion, shared pacts, or an identical token.

- [[Falatir's Concealed Coin]] and [[The Fox's Cursed Coins]] — separate objects, retained for comparison only.
