---
type: Creature
date: 04-09-2026
world: Astodan
status: Alive
summary: Supernatural speaking fox associated with cursed coins, bargains and soul manipulation; reported ruler of the Shadowfell.
attitude: Hostile
alignment: Unknown
aliases: []
tags: []
campaigns:
- Sands of Desolation
subtype: NPC
statusAsOf: '[[Back from the Break!]]'
location: '[[Worlds/Astodan/Places/Shadowfell (Astodan)|Shadowfell (Astodan)]]'
home: null
origin: null
affiliations: []
relations:
- person: '[[Worlds/Astodan/People/Raven Queen|Raven Queen]]'
  type: Displaced ruler and reported prisoner
  certainty: Narci and Frail Grim testimony S52/65
- person: '[[Campaigns/Sands of Desolation/The Party/Wynn|Wynn]]'
  type: Victim of branding and attempted severing of divine light
  certainty: Wynn’s S57 testimony
- person: '[[Campaigns/Sands of Desolation/The Party/Thornwick|Thornwick]]'
  type: Personal adversary and victim of soul-linked impairment
  certainty: Observed S72/75; earlier private encounters and claims about son unverified
- person: '[[Campaigns/Sands of Desolation/The Party/Caspian|Caspian]]'
  type: Victim of soul-linked wing impairment
  certainty: Observed S72
- person: '[[Campaigns/Sands of Desolation/The Party/Jonks|Jonks]]'
  type: Recipient of unexplained coin and victim of bodily manipulation
  certainty: S17 and S75
- person: '[[Worlds/Astodan/People/Chalar-Nali|Chalar-Nali]]'
  type: Opponent whose settlement was reportedly destroyed by Fox and Nightwalkers
  certainty: Char testimony S67
portrait: null
---
# The Fox

> [!fas-infobox|right] ✧ NPC Overview
> ```dataviewjs
> const portrait = dv.current().portrait;
> if (portrait) {
>   const path = typeof portrait === "string"
>     ? portrait.replace(/^\[\[|\]\]$/g, "")
>     : portrait.path;
>   const file = app.metadataCache.getFirstLinkpathDest(path, dv.current().file.path);
>   if (file) {
>     const img = dv.el("img", "", {
>       attr: { src: app.vault.getResourcePath(file), alt: dv.current().file.name }
>     });
>     img.style.width = "100%";
>     img.style.maxHeight = "260px";
>     img.style.objectFit = "contain";
>   }
> }
> ```
> *`=this.summary`*
>
> **Status:** `INPUT[inlineSelect(option(Unknown), option(Alive), option(Undead), option(Dead), option(Missing), option(Presumed Dead)):status]`
>
> **Status As Of:** `=this.statusAsOf`
>
> **Attitude**: `INPUT[inlineSelect(option(Unknown), option(Helpful), option(Friendly), option(Indifferent), option(Mixed), option(Unhelpful), option(Hostile)):attitude]`
>
> **Last Known Location:** `=this.location`
>
> **Aliases:** `INPUT[inlineList:aliases]`

## Description

A speaking fox associated with supernatural bargains, curses and soul-related dealings. According to [[Narci]], it appeared in the Shadowfell within roughly twenty years and beat back the Raven Queen, apparently with unidentified assistance. [[Wynn]] identifies the disguised Fox as the one who branded him and attempted to sever his divine light; he says it now rules the Shadowfell and suspects it is gathering an undead army. It is also associated with the breach of [[Weary]]'s sanctum and an unspecified soul separation. Narci identifies its refuge as the [[City of Brass (Shadowfell)|Shadowfell City of Brass]]. According to [[Frail Grim]], it began taking over shortly after Wynn’s banishment and created the magical cage binding the [[Raven Queen]]. Its arrival and takeover need not be the same event. Its demonstrated powers include severing soul-linked limb function without physically removing limbs and rearranging body parts. It states that it wants to enjoy both realms without traveling between them and attributes planar convergence to a lich above the Shadowfell. Its true nature, full intentions and the identity of its allies remain unknown.

## Relationships & Affiliations
```dataviewjs
const current = dv.current();
const affiliations = current.affiliations ?? [];

if (affiliations.length) {
    dv.table(
        ["Organization", "Status", "Certainty", "Role"],
        affiliations.map(a => [
            a.organization ?? "-",
            a.status ?? "Unknown",
            a.certainty ?? "Unknown",
            a.role || "-"
        ])
    );
}
```
```dataviewjs
const current = dv.current();
const relations = current.relations ?? [];

if (relations.length) {
    dv.header(3, "Known Personal Relationships");

    dv.table(
        ["Person", "Relationship", "Certainty"],
        relations.map(r => [
            r.person ?? "-",
            r.type ?? "Unknown",
            r.certainty ?? "Unknown"
        ])
    );
}
```
```dataviewjs
const current = dv.current();

const worldPeople = dv.pages(`"Worlds/${current.world}/People"`);

const partyMembers = dv.pages('"Campaigns"')
    .where(p =>
        p.type === "Creature" &&
        p.subtype === "PC" &&
        p.world === current.world
    );

const people = [...worldPeople, ...partyMembers]
    .filter(p =>
        p.type === "Creature" &&
        ["NPC", "PC"].includes(p.subtype) &&
        p.file.path !== current.file.path
    );

const incoming = [];

for (const person of people) {
    for (const relation of person.relations ?? []) {
        const target = relation.person;
        if (!target) continue;

        const matches =
            target.path === current.file.path ||
            String(target) === current.file.name ||
            String(target) === `[[${current.file.name}]]`;

        if (matches) {
            incoming.push({
                person: person.file.link,
                type: relation.type ?? "Unknown",
                certainty: relation.certainty ?? "Unknown"
            });
        }
    }
}

if (incoming.length) {
    incoming.sort((a, b) =>
        a.person.path.localeCompare(b.person.path)
    );

    dv.header(3, "Referenced By");

    dv.table(
        ["Person", "Their Relationship", "Certainty"],
        incoming.map(r => [
            r.person,
            r.type,
            r.certainty
        ])
    );
}
```


## Related Quests
```dataviewjs
const current = dv.current();

// Search quests across campaigns.
const quests = dv.pages('"Campaigns"')
    .where(q =>
        q.type === "Quest" &&
        String(q.status ?? "").trim().toLowerCase() !== "undiscovered" &&
        q.world === current.world
    );

// Normalize arrays, Dataview DataArrays, and single values.
function toArray(value) {
    if (value == null) return [];
    if (Array.isArray(value)) return value;
    if (typeof value.array === "function") return value.array();
    return [value];
}

// Resolve a wikilink or Dataview link to its actual file.
function resolveFile(value, sourcePath) {
    if (!value) return null;

    const raw = value.path
        ? value.path
        : String(value)
            .replace(/^!?\[\[|\]\]$/g, "")
            .split("|")[0];

    return app.metadataCache.getFirstLinkpathDest(
        raw,
        sourcePath
    );
}

const results = [];

for (const quest of quests) {
    const roles = [];

    // Check whether this NPC is the quest giver.
    const giver = resolveFile(
        quest.questGiver,
        quest.file.path
    );

    if (giver?.path === current.file.path) {
        roles.push("Quest Giver");
    }

    // Check general quest involvement.
    const involved = toArray(quest.people).some(value => {
        const file = resolveFile(value, quest.file.path);
        return file?.path === current.file.path;
    });

    if (involved && !roles.includes("Quest Giver")) {
        roles.push("Involved");
    }

    if (roles.length) {
        results.push({
            quest: quest.file.link,
            campaign: quest.campaign ?? "-",
            involvement: roles.join(", "),
            status: quest.status ?? "Unknown"
        });
    }
}

if (results.length) {
    results.sort((a, b) =>
        String(a.campaign).localeCompare(String(b.campaign)) ||
        a.quest.path.localeCompare(b.quest.path)
    );

    dv.table(
        ["Quest", "Campaign", "Involvement", "Status"],
        results.map(r => [
            r.quest,
            r.campaign,
            r.involvement,
            r.status
        ])
    );
}
```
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

const mysteries = dv.pages('"Campaigns"')
    .where(m =>
        m.type === "Mystery" &&
        Array.from(m.people ?? [])
            .some(person => matchesLink(person, current))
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

- **Sessions 6, 11–13 and 66:** Character-specific encounters and disclosures are preserved in the restricted chronology below; the Session 52 recognition does not establish that the party had this information earlier.



- **[[Session of Nat 20s]] (Session 17) — Jonks’s coin:** The Fox gave [[Jonks]] a coin. No effect, purpose, or later consequence is established in the recovered material. This coin must **not** be assumed identical to the Fox’s earlier iron token, [[Grayson]]’s coin, or other coins encountered in the campaign.

- **[[Lore Galore]] (Session 52):** [[Narci]] identifies the Fox from [[Wynn]]’s drawing, describes its rise in the Shadowfell and attributes the cursed coins to it. Wynn identifies it as the entity that banished him. [[Isabelle]] recalls its earlier claim about [[Falatir]] and the lich; the claim remains unverified. See [[The Fox's Rise to Power]] and [[The Fox's Cursed Coins]].

- **[[The Gay Clicker]] (Session 57):** [[Wynn]] says the disguised Fox branded him, attempted to sever his divine light, and now rules the Shadowfell after the [[Raven Queen]] lost control. Suspects the Fox is amassing an undead army. Fox also associated with an unspecified soul separation and breach of [[Weary]]’s sanctum.

- **[[We Go Under Mourn]] (Session 63):** [[Narci]] identifies the Shadowfell City of Brass counterpart as his refuge and him as current ruler.

- **[[Castlevania]] (Session 65):** Frail reports he created the cage binding the [[Raven Queen]] and began taking over shortly after [[Wynn]]’s exile. The timing does not establish causation; earlier [[Narci]] estimate concerns appearance, not necessarily takeover.


- **[[Rest in Embers]] (Session 67):** [[Chalar-Nali]] attributes the destruction of [[Ember's Rest|Ember’s Rest]] to the Fox and his [[Nightwalker|Nightwalkers]], in reprisal for a hunting-ground fire; the party recognizes a possible connection to its own fire. She warns that [[Light Bomb|Light Bombs]] destroy active Fox-tainted beings. [[Waffles]]’s susceptibility is not established.

- **[[Here comes Trouble, and make it Double]] (Session 72):** Manifests through a white pillar in black ichor, severs Waffles’s soul-linked leg function and Thornwick’s and Caspian’s wing function. Accuses Waffles of betrayal; the accusation is unverified.
- **[[Back from the Break!]] (Session 75):** The first spire’s destruction partially reverses Waffles’s and Thornwick’s injuries. Appears as a small black ichor-like creature, rearranges Jonks’s hands, claims to have deformed Thornwick’s son, and says a lich above the Shadowfell directs planar convergence. States his own aim is to enjoy both realms without traveling between them. His claims about the son and lich remain testimony.

- **[[Campaigns/Sands of Desolation/Session Journal/A Change of Feathers|A Change of Feathers]] (Session 77) — aftermath, not a Fox sighting: Jonks receives a raven-like transformation and an inscription denouncing the Fox; the following recap describes devotion to the Raven Queen. Whether all Fox influence was removed is unconfirmed.
- **[[Campaigns/Sands of Desolation/Session Journal/Quicky Licky Thornwicky|Quicky Licky Thornwicky]] (Session 78) — aftermath: The northern spire is the second destroyed, fulfilling the minimum assigned objective; the third remains standing. No new direct appearance by the Fox, and no proof that every curse was removed.

> [!warning]- December 29 — ichor association and chronology (restricted)
> Mason reiterates coin ownership and identity at S12 breach, already OOC confirmed by Wiley. Emily recalls the separate Wastes pool encounter near [[Worlds/Astodan/Places/City of Rust|City of Rust]], followed by Nightwalker pursuit. Compare S11 coin/dream, S52 coins, S72 pool, S75 ichor-like creature and private S86.5 mother vision; no same-substance or family link proven. Narci’s ~20-year estimate concerns Shadowfell arrival. See [[Campaigns/Sands of Desolation/Player Knowledge & Theories/The Fox and Black Ichor Theory|The Fox and Black Ichor Theory]], [[Campaigns/Sands of Desolation/Mysteries/The Identity of Soren’s Mother|The Identity of Soren’s Mother]], [[Campaigns/Sands of Desolation/Mysteries/Where Is Thornwick's Son|Where Is Thornwick's Son]].
>
> Source: [[Reconstruction/Sands of Desolation/Production Supplemental Updates/2026-12-29 - Lore and Theory Evidence Supplement|December 29 evidence supplement]].

## Additional Details

> [!warning]- Private character chronology
> - **[[A Second Session has Hit the Towers|Session 6]] — private encounter:** Met [[Falatir]] privately outside the sanctum at the protected [[Gilded Lands]]/[[Dwarven Forge]] border camp. The exchange made clear their established patron-like association and the Fox's interest in the shards. He described himself as watching over allies and investments, then returned toward the Gilded Lands. A token he displayed left an impression later recognized by [[Thornwick]] as something sorrowfully familiar, though Thornwick could not explain why. The other party members were not necessarily privy to the conversation.
> - **[[Amorphous Dreams|Session 11]]:** [[Thornwick]] dreamed of a dark figure who threatened his son and seemed consistent with the Fox. The figure was **not** explicitly identified in the recording; player interpretation and the older journal favor this possibility.
> - **[[We Meet the Fox|Session 12]]:** A powerful dark visitor approached [[Thornwick]] and [[Isabelle]] at camp and breached a *Private Sanctum*. The players identified the figure as **the Fox**, and Wiley agreed **out of character**. The figure did not introduce itself by that name to those characters. It described [[Falatir]]'s bargain and Isabelle's two-of-five soul-shard state, but those claims are not independently established facts. The later Session 52 DM clarification fixes Isabelle’s fragments at four total, three recovered, superseding the earlier two-of-five claim.
> - **[[We find Thornwick's Son|Session 13]]:** During a private experience in the Wastes, [[Thornwick]] perceived a presence connected to his skull mask and a coin carried by [[Grayson]]. The recording links that presence to the Fox; the player believes Thornwick likely knew the name by this point. **The coin's identity and equivalence to the earlier iron token remain unproven.** This is not evidence that the Fox physically appeared to the party or that everyone knew of the experience.
> - **[[Waffles cries after a rock]] (Session 66):** [[Waffles]] privately recounts his transformation and isolation to several companions; denies bargaining, and [[Aldren]] reveals witnessing his revival in Shadows Over Mourn. His companions do not learn the full truth.

Session 75 remains the last confirmed direct appearance, in the Shadowfell forest; the City of Brass counterpart is his reported refuge, not a witnessed current location. Narci’s approximate twenty-year arrival estimate differs from Frail Grim’s account of the later takeover around Wynn’s exile. The unnamed lich allegedly directing convergence is not established as Xerac. The Cult of Bones banner is explicitly distinct from the Fox’s army. Zorth’s possession/distribution of cursed coins does not establish loyalty or identify his master. The Session 57 soul-separation referent remains unclear. Every token and coin has its own recorded provenance; no forced identity merges.

> [!warning]- ✧ Out-of-Character Knowledge
> *Player-only information. Record the source of each revelation and do not treat it as party knowledge.*
>
> **Earlier-campaign history — [[Waffles]]'s account (retrospective player recollection, 2026-11-08)**
> - Before *Sands of Desolation*, the player character later known as **[[Waffles]]** was an ordinary paladin in his hometown. He rescued a **dark-red fox** from a hunter's trap. As he did favors for the fox, it granted him increasing power, while the favors and bargains grew more dangerous and extreme.
> - [[Waffles]] and a group of fellow paladins or soldiers were eventually lured into a giant nest, **possibly belonging to chitines and a choldrith** (the player is uncertain of the creature identification). The Fox appeared and offered a choice described as **their souls or their lives**. They survived the creatures but were transformed and bound to the Fox.
> - [[Waffles]] became a **yuan-ti capable of shifting between a snake-like and a more humanoid form**; the exact subtype is not established here. He became one of the Fox's favorite playthings. His **Hexblade warlock** powers were granted through the Fox. In the earlier campaign, Waffles concealed his bond and dealings with the Fox from the other party members.
> - [[Waffles]] was originally an **Oath of the Crown paladin**. After his bargain with the Fox, his oath tenets were rewritten (order not established) as: **"The Fox's word is Law"**, **"Do not gossip about the Fox"**, and **"Dying is Gay"**. These are the player's exact recollected oath wordings, not general rules imposed on others.
> - **Unresolved question:** Wiley’s pre-[[Waffles cries after a rock|Session 66]] clarification supports the curse and binding to the Fox’s will; the precise means and limits of direct magical compulsion remain unconfirmed. [[Waffles]] has never truly challenged him.
>
> **What the player recalls being established during the earlier campaign**
> - The Fox was a **chaotic, antagonistic, exceptionally powerful entity**. He had **conquered the Feywild** and sought to extend his dominion into the **[[Material Plane]]**.
> - The DM confirmed that the Fox **came from the Shadowfell**, consistent with the player's original backstory premise.
>
> **Provenance and chronology**
> - The rescue, bargains, nest, transformation and relationship originated in the player's previous-character backstory, which the DM was free to reinterpret. The setting claims above were understood by the player to have been confirmed in that earlier campaign. This recollection is **not** evidence that the SOD party knew these facts by Session 6.
> - The previous-campaign [[Waffles]] account should not be injected into Waffles's later SOD character note or used to establish the Fox's intentions toward [[Falatir]] without evidence from an appropriately dated SOD session. Refer to the restricted [[A Second Session has Hit the Towers|Session 6]] history above for the character-specific encounter.

> [!note]- Private historical clarification (OOC)
> [[2026-12-10 Batch 20 Waffles Pre-Session 66 DM Clarification]] records Wiley’s account of [[Waffles]] as cursed and bound to the Fox’s will, repeatedly revived by him and reluctant to serve. This supports the binding as a narrative fact, not a specific compulsion mechanic. The player confirms a life-saving bargain, not the denial in the [[Waffles cries after a rock|Session 66]] confession.

> [!warning]- Restricted character knowledge / retrospective evidence
> **Falatir:** The Session 6 private encounter supports an established acquaintance and sponsor-like connection, not confirmed warlock patronage or exact bargain. **Waffles:** Owner confirms the Fox is his Hexblade warlock patron, source of his curse and transformation and the binding to his will. Preserve the earlier-campaign recollection, deliberate misleading denial in S66, and exact oath wordings already recorded above. The limits of direct magical compulsion are unknown; Waffles’s character-specific knowledge is not party-wide.

> [!note]- Legacy alignment (OOC)
> Prior recorded alignment: **Unaligned**. Independent confirmation was not located in the in-scope evidence review; current alignment metadata is Unknown. The prior value is retained here for provenance, not established canon.
