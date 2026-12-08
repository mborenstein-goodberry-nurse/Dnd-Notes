---
type: Creature
subtype: PC
date: 03-29-2026
campaign: Sands of Desolation
world: Astodan
summary: 'Shared-body roster anchor: Arthur Morgan died in Session 46; Damien and Soren survive in the body. Individual
  histories are tracked separately.'
status: Active
aliases:
- Arthur
- Arthur Morgan
- Arthur/Damien/Soren
- Damien/Soren
tags: []
attitude: Helpful
alignment: Unaligned
statusAsOf: '[[Campaigns/Sands of Desolation/Session Journal/Thornwick Fingered Gideon... TO DEATH!!!|Thornwick Fingered Gideon... TO DEATH!!!]]'
player: Emily
race: '[[Human]]'
class: '[[Paladin]]'
subclass: '[[Oath of Redemption]]'
level: 15
startingLevel: 9
home: '[[Sparrow]]'
location: '[[Worlds/Astodan/Places/Gaia''s Cradle|Gaia''s Cradle]]'
affiliations: []
relations:
- person: '[[Campaigns/Sands of Desolation/Other/Damien Castellanos|Damien Castellanos]]'
  type: Formerly shared physical body (Arthur died Session 46)
  certainty: Confirmed
- person: '[[Campaigns/Sands of Desolation/Other/Soren|Soren]]'
  type: Formerly shared physical body (Arthur died Session 46)
  certainty: Confirmed
- person: '[[Worlds/Astodan/People/Sprout|Sprout]]'
  type: Former warlock familiar (adopted by Soren after Arthur’s death)
  certainty: Confirmed by player review (Session 34)
image: '[[z_Assets/Sands of Desolation/Arthur Morgan (2).jpg]]'
---

# Arthur Morgan

> [!fas-infobox] ✧ Party Member Overview
> ![[z_Assets/Sands of Desolation/Arthur Morgan (2).jpg|240]]
>
> **Player:** `VIEW[{player}]`
>
> **Race:** `=this.race`
>
> **Class:** `$= (() => { function formatPartyClass(character) { const list = value => value == null ? [] : (Array.isArray(value) || dv.isArray(value)) ? Array.from(value) : [value]; const text = value => value == null ? "" : typeof value.markdown === "function" ? value.markdown() : String(value).trim(); const present = value => { const s = text(value); return s !== "" && s.toLowerCase() !== "null"; }; const knownSubclass = value => present(value) && text(value).toLowerCase() !== "unknown"; const classes = list(character.class); const subclasses = list(character.subclass); const classText = classes.filter(present).map(text).join("; "); const subclassText = subclasses.filter(knownSubclass).map(text).join("; "); if (!classText) return subclassText ? "Subclass: " + subclassText : "-"; if (!subclassText) return classText; if (classes.length === subclasses.length && classes.every(present)) { return classes.map((value, i) => text(value) + (knownSubclass(subclasses[i]) ? " (" + text(subclasses[i]) + ")" : "")).join("; "); } return classText + " (Subclasses: " + subclassText + ")"; } return formatPartyClass(dv.current()); })()`
>
> **Level:** `VIEW[{level}]`
>
> **Status:** `INPUT[inlineSelect(option(Active), option(Away), option(Departed), option(Retired), option(Missing), option(Presumed Dead), option(Dead), option(Player Departed), option(Unknown)):status]`
>
> **Home:** `=this.home`
>
> **Last Known Location:** `=this.location`

## Description

**Level history (OOC):** Starting level 9 (Session 1); current/final level 13 at the Session 37 reconstruction checkpoint, based on shared party progression. Returned to Active status in Session 37.

Arthur Morgan is a **human paladin in the party's roster**, originally from [[Sparrow]]. He has deliberately presented a **disguised appearance** to others; in a private conversation with [[Campaigns/Sands of Desolation/The Party/Thornwick|Thornwick]], he explained that people perceived as different had been mistreated. The appearance underneath that disguise has not been securely documented. Arthur and [[Campaigns/Sands of Desolation/Other/Damien Castellanos|Damien Castellanos]] are distinct people sharing the same body, a secret first explicitly discussed with only selected companions. [[Campaigns/Sands of Desolation/Other/Soren|Soren]] is documented separately; do not assign a particular scene to him without evidence.

**Individual status as of Session 46: Dead.** Graves shoots off the shared body’s leg, then extracts Arthur with a device driven into its chest, removing him from the shared system; the body and its other occupants survive. The metadata `status: Active` describes the shared-body roster only, not Arthur’s survival. Retain the historical filename and existing links pending review of a longer-term roster arrangement. Arthur’s individual final working level remains 13. At Batch 14 the numeric level field advances to 14 solely for the surviving shared-body roster anchor; it does not describe Arthur’s individual advancement. No class change inferred.

## Background & History

Arthur recalled growing up in **Sparrow**, in the care or company of an elderly couple he regarded as family; their exact relationship is unknown. He later concealed his appearance, explaining the decision to Thornwick in [[Campaigns/Sands of Desolation/Session Journal/A Second Session has Hit the Towers|Session 6]]. In a private conversation during [[Campaigns/Sands of Desolation/Session Journal/We Meet the Fox|Session 12]], he trusted [[Campaigns/Sands of Desolation/The Party/Diane|Diane]] and [[Campaigns/Sands of Desolation/The Party/Weary|Weary]] with the existence of Damien, who briefly spoke for himself. Why their consciousnesses share a body, and how control is determined, were not explained.

## Personality & Motivations

Arthur has demonstrated **selective trust and guardedness** about matters that could expose him to prejudice or danger. The conversations with Thornwick, Diane, and Weary show a willingness to confide in particular companions rather than the entire party. In conflict he can be direct and forceful; he helped fight the tower's threats, defeated the Caldera's living mound, and was involved in the frightening struggle over Hero's Bane. His red-eyed behavior in [[Campaigns/Sands of Desolation/Session Journal/Into the Fiery Butthole|Session 20]] and possible third presence in [[Campaigns/Sands of Desolation/Session Journal/A Mound of Flesh|Session 21]] must **not** be assigned to Arthur's ordinary personality without confirming who was acting. Self-protection is an evidenced reason for his disguise; a longer-term personal objective has not been clearly established.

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

    // Check whether this Character is the quest giver.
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
    dv.header(2, "Related Quests");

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


- **[[Campaigns/Sands of Desolation/Session Journal/It Begins...|It Begins...]] (Session 1):** Arthur described [[Sparrow]] as his hometown, where he lived with an elderly couple whom he regarded as family. Their precise relationship was not established in the surviving Session 1 notes; this detail comes from the player's retrospective recollection.
- **[[Campaigns/Sands of Desolation/Session Journal/Prison Scheming|Prison Scheming]] (Session 2.5) to [[Campaigns/Sands of Desolation/Session Journal/Happy Hunger Games!|Happy Hunger Games!]] (Session 3) — Billy disguise:** Arthur operated as guard **Billy** during the captivity at Ingrail's estate. Wiley recalls Arthur disclosed this disguise only to [[Campaigns/Sands of Desolation/The Party/Thornwick|Thornwick]]; exact moment and method remain unclear. This is retrospective history, not evidence that [[Campaigns/Sands of Desolation/The Party/Diane|Diane]] or [[Campaigns/Sands of Desolation/The Party/Weary|Weary]] knew during the escape.

- **[[Campaigns/Sands of Desolation/Session Journal/We Give a Celestial a Piss Kink|We Give a Celestial a Piss Kink]] (Session 4) — Imprisoned idol:** Arthur joined [[Cain]] in urinating toward the invisible captive and pedestal in the short tower of [[Tower of Icarus]]. The captive was later revealed to be a [[The Wanderer's Guide to the Multiverse/Bestiary/Radiant Idol|Radiant Idol]].
- **[[Campaigns/Sands of Desolation/Session Journal/A Second Session has Hit the Towers|A Second Session has Hit the Towers]] (Session 6) — Escape and confidence:** Arthur survived the collapsing bridges; an attempted giant-owl rescue briefly caught his hair. Later, during a private conversation with [[Thornwick]], Arthur admitted that the appearance he presented to others was a **disguise**, adopted after mistreatment of those perceived as different. His concealed appearance was **not revealed** in this conversation, and this admission was not established as shared party knowledge.

> [!warning]- ✧ Reconstruction provenance (OOC)
> Do not infer the details of Arthur's hidden appearance, the purpose of later aliases, or any future identity developments from this Session 6 confidence. His existing `status` and `statusAsOf` fields reflect another point in the legacy archive and are not overwritten by this historical addendum. Evidence: B07, B09–B10 and the approved journals.

- On the road toward [[Worlds/Astodan/Places/The Wastes|the Wastes]], Arthur told [[Diane]] and [[Weary]] in private that **Arthur and [[Campaigns/Sands of Desolation/Other/Damien Castellanos|Damien]] were separate consciousnesses sharing one body** and briefly presented Damien. He did not establish how this happened, and only part of the company was trusted with the truth. Earlier aliases (including [[Campaigns/Sands of Desolation/Other/Soren|Soren]]) should not be casually conflated into an explained origin.
- The original Session 12 journal retrospectively attributes two missing guild rings to Arthur/[[Campaigns/Sands of Desolation/Other/Damien Castellanos|Damien]]. The surviving session recordings do not independently document the theft or a confession. This remains a **source attribution with uncertain proof**, not an established public allegation.

- **[[Campaigns/Sands of Desolation/Session Journal/Blueberry Weary|Blueberry Weary]] (Session 14):** The original journal credits Arthur with finishing the undead battle in [[Worlds/Astodan/Places/The Wastes|the Wastes]]. At the Pirate King's court he was described as dark-haired and on friendly terms with [[Worlds/Astodan/People/Graves Hellborne|Graves Hellborne]]. His necklace bore a red-stained [[Worlds/Astodan/Organizations/Phantom Blades|Phantom Blades]] emblem. The player suspected this could be [[Campaigns/Sands of Desolation/Other/Damien Castellanos|Damien]]'s form, but **which individual was in control is unconfirmed**. [[Campaigns/Sands of Desolation/The Party/Diane|Diane]] and [[Campaigns/Sands of Desolation/The Party/Weary|Weary]] had learned the shared-body secret privately in Session 12; do not extend that knowledge to the entire party.

- **[[Campaigns/Sands of Desolation/Session Journal/Into the Fiery Butthole|Into the Fiery Butthole]] (Session 20):** Used a frightening display as the party fought over the apparent sword; his eyes appeared **red**. Neither the witness testimony nor the later review proves which shared-body person was controlling his actions.
- **[[Campaigns/Sands of Desolation/Session Journal/A Mound of Flesh|A Mound of Flesh]] (Session 21):** Destroyed the living mound and struck [[Campaigns/Sands of Desolation/The Party/Weary|Weary]] in the turmoil. Zach noted an apparent **third personality**, but the player did not recall a definite reveal. [[Campaigns/Sands of Desolation/Other/Soren|Soren]] is a retrospective candidate, **not a confirmed in-scene identity**.

- **[[Campaigns/Sands of Desolation/Session Journal/Away to the Caldera!|Away to the Caldera!]]:** Continued with the party through the [[Worlds/Astodan/Places/Luciferian Caldera|Caldera]]; its members were aware that the shared body could exhibit different voices or behavior. The player's retrospective identification of a third presence as [[Campaigns/Sands of Desolation/Other/Soren|Soren]] does **not** establish that Soren introduced himself then.
- **[[Campaigns/Sands of Desolation/Session Journal/Free of the Sword|Free of the Sword]]:** [[Campaigns/Sands of Desolation/Other/Damien Castellanos|Damien]] was with the companions investigating the obelisk; the exact participation of Arthur or the third person is not separately established.
- **[[Campaigns/Sands of Desolation/Session Journal/A Soul of Light|A Soul of Light]]:** [[Campaigns/Sands of Desolation/Other/Damien Castellanos|Damien]] scouted the crater rim and identified the route to a structure and stairs leading down into the [[Worlds/Astodan/Places/Luciferian Caldera|Caldera]].

- **[[Campaigns/Sands of Desolation/Session Journal/Leaving the Battlefield|Leaving the Battlefield]] (Session 27):** The shared body is involved in the argument over joining the [[Campaigns/Sands of Desolation/Mysteries/The Hemisphere of Gideon|engine hemispheres]]. The transcript associates the most violent gauntlet retaliation with [[Campaigns/Sands of Desolation/Other/Soren|Soren]]; the player thinks that attribution likely, but the precise transitions among Arthur, [[Campaigns/Sands of Desolation/Other/Damien Castellanos|Damien]] and Soren remain unclear. Do not assign all acts to Arthur as an individual.
- **[[Campaigns/Sands of Desolation/Session Journal/To the Infinidungeon!|To the Infinidungeon!]] (Session 28):** Emily temporarily plays [[Campaigns/Sands of Desolation/The Party/Mirage|Mirage]] instead, while the Arthur/[[Campaigns/Sands of Desolation/Other/Damien Castellanos|Damien]]/[[Campaigns/Sands of Desolation/Other/Soren|Soren]] body takes a break. The shared body temporarily leaves the main company on a sidequest, as confirmed by the campaign note-taker during Batch 10. **Away** indicates temporary separation, not permanent departure, injury or death. The player recalls Damien undertaking the Wastes expedition with Thornwick; see [[Reconstruction/Sands of Desolation/Phase 3/SOD_Phase3_Batch12_Thornwick_and_Damien_Wastes_Expedition|Wastes expedition]]. This does not establish Arthur’s control during individual scenes.

- **[[Campaigns/Sands of Desolation/Session Journal/A Whole Thang|A Whole Thang]] (Session 34):** [[Worlds/Astodan/People/Sprout|Sprout]], his carrot golem warlock familiar, is rediscovered by [[Campaigns/Sands of Desolation/The Party/Noisy Owlbear|Owlbear]] in the cart.

- **[[Campaigns/Sands of Desolation/Session Journal/Death of a Wanderer|Death of a Wanderer]] (Session 36):** In a separate scene, [[Worlds/Astodan/People/Evil Noisy Owlbear|Evil Owlbear]] attempts unsuccessfully to turn Arthur and [[Campaigns/Sands of Desolation/The Party/Thornwick|Thornwick]] against the party. Main party did not witness this; Arthur remains Away.

- **[[Campaigns/Sands of Desolation/Session Journal/Duality of Mason|Duality of Mason]] (Session 37):** Reunites with the company in Sirvana alongside [[Campaigns/Sands of Desolation/The Party/Thornwick|Thornwick]].

- **[[Campaigns/Sands of Desolation/Session Journal/Highlander Rules|Highlander Rules]] (Session 40):** Present at the royal ball; shared-body presence does not establish who controlled every scene.

- **[[Campaigns/Sands of Desolation/Session Journal/We Invent Consent|We Invent Consent]] (Session 42):** Engages in unspecified covert activity with [[Campaigns/Sands of Desolation/The Party/Ozzy|Ozzy]].

- **[[Campaigns/Sands of Desolation/Session Journal/Perserverance|Perserverance]] (Session 46):** [[Worlds/Astodan/People/Graves Hellborne|Graves Hellborne]] describes Arthur as something resembling a virus and demands his son back before shooting off the shared body’s leg and extracting Arthur with a device. Arthur dies as a separate consciousness; Damien and Soren are knocked unconscious and Isabelle gets them toward safety. The identity of Graves’s son and operation of the device remain unknown.

- **[[Campaigns/Sands of Desolation/Session Journal/Zach Dies Again|Zach Dies Again]] (Session 47):** **Shared-body record only:** Damien and Soren receive a peg leg seared onto the stump; Arthur remains individually dead.

- **[[Campaigns/Sands of Desolation/Session Journal/The Whole Burrito|The Whole Burrito]] (Session 49):** **Shared-body record only:** Soren is recorded exploring Renline; independent Damien activity is not established.

- **[[Campaigns/Sands of Desolation/Session Journal/Lore Galore|Lore Galore]] (Session 52):** **Shared-body roster anchor only:** Damien and Soren survive Arthur; the body advances with the party to **Level 15**. Damien recommends the Woods of Wonder and reports that Sylas made him. Do not assign these actions, the patron encounter or the new level to Arthur individually. See [[Campaigns/Sands of Desolation/Other/Damien Castellanos|Damien Castellanos]] and [[Campaigns/Sands of Desolation/Other/Soren|Soren]].

- **[[Campaigns/Sands of Desolation/Session Journal/Let us Battle!|Let us Battle!]] (Session 53):** The surviving shared-body occupants participate in the northern wall defense; [[Campaigns/Sands of Desolation/Other/Soren|Soren]] acts. Arthur remains dead.

- **[[Campaigns/Sands of Desolation/Session Journal/The Battle Rages On|The Battle Rages On]] (Session 54):** Both [[Campaigns/Sands of Desolation/Other/Soren|Soren]] and [[Campaigns/Sands of Desolation/Other/Damien Castellanos|Damien Castellanos]] are named during the battle; Damien banishes eleven creatures.

- **[[Campaigns/Sands of Desolation/Session Journal/Bring Back Bang!|Bring Back Bang!]] (Session 55):** Soren pours a cauldron’s contents onto two Radiant Idols. Arthur remains dead.

- **[[Campaigns/Sands of Desolation/Session Journal/Thornwick Fingered Gideon... TO DEATH!!!|Thornwick Fingered Gideon... TO DEATH!!!]] (Session 56):** The surviving shared-body occupants were likely present at the final battle (DM recollection); controller and individual actions unknown. Arthur remains dead.

## Additional Details

**Class build (OOC, confirmed by player Emily, November 2026):** Arthur uses the **Oath of Redemption** paladin subclass. Damien and Soren have different subclasses; see their supplemental biographies. Their builds should not be used to infer which person controlled a historical scene.

### Shared Body — Identity Reference

- **Party roster:** This is the only Party Member note for the shared body. [[Campaigns/Sands of Desolation/Other/Damien Castellanos|Damien]] and [[Campaigns/Sands of Desolation/Other/Soren|Soren]] have independent supplemental biographies, not additional roster entries. This is an organizational choice, not a statement that they are the same person.
- **Private disclosure:** Arthur and Damien described themselves as distinct consciousnesses in [[We Meet the Fox|Session 12]]. Their exact origin and how their coexistence works were not established in that scene.
- **Possible later appearance:** The original [[Blueberry Weary|Session 14]] journal speculates that Arthur may have appeared as Damien at the Pirate King's court; **the identity in control is unconfirmed**.

> [!warning]- ✧ Out-of-Character Identity & Link Notes
> The campaign note-taker confirms Arthur is a **changeling**. The existing displayed `race: Human` metadata remains unchanged for now, reflecting Arthur's earlier presentation rather than establishing his actual race as publicly known.
>
> The campaign note-taker also confirms that Arthur and Damien sometimes compete for control and have substantially overlapping, but not identical, personal histories. Do not invent which individual experienced an ambiguous event.
>
> The player confirms **[[Campaigns/Sands of Desolation/Other/Soren|Soren]]** as a third distinct individual and the attacker at the Session 17 orc settlement. In a later DM clarification, Wiley recalled **Soren confessed** to Diane, Grayson, Thornwick, and Weary. The exact timing and other witnesses remain unverified; see Soren's biography.
>
> The simple legacy aliases **Soren** and **Soren Hellborne** now resolve to Soren's own supplemental biography. Composite aliases **Arthur/Damien/Soren** and **Damien/Soren** remain temporarily on this roster note to avoid disrupting unreviewed later-session links; they do not imply that the people are interchangeable.

### Unique Abilities

### Inventory

> [!note]- Additional character art
> **Portrait sketch**
> ![[z_Assets/Sands of Desolation/Arthur Morgan.jpg|360]]
