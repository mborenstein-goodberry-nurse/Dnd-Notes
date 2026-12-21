---
type: Creature
subtype: PC
date: 04-09-2026
campaign: Sands of Desolation
world: Astodan
player: Mason
race: '[[Human]]'
class:
- '[[Cleric]]'
- '[[Druid]]'
subclass:
- '[[Life Domain]]'
- '[[Circle of Stars]]'
level: 17
startingLevel: 9
status: Active
statusAsOf: '[[Lich, Please]]'
home: '[[Helm]]'
location: '[[Hallowed Bastion]]'
affiliations: []
relations:
- person: '[[Weary]]'
  type: Husband
  certainty: Confirmed
- person: '[[Gavin Aceso]]'
  type: Adoptive father
  certainty: Confirmed
- person: '[[Auriel Tabbris]]'
  type: Biological mother
  certainty: Confirmed
- person: '[[Joseph Caldwell]]'
  type: Biological father
  certainty: Confirmed
- person: '[[Worlds/Astodan/People/Apollo|Apollo]]'
  type: Deity worshipped
  certainty: S0 background; S58 disclosure
- person: '[[Worlds/Astodan/People/Ernon Quest|Ernon Quest]]'
  type: Father-in-law
  certainty: Confirmed family relationship via marriage; personal meeting only where recorded
- person: '[[Worlds/Astodan/People/Divari Quest|Divari Quest]]'
  type: Mother-in-law
  certainty: Confirmed family relationship via marriage; personal meeting only where recorded
- person: '[[Worlds/Astodan/People/Warrick|Warrick]]'
  type: Brother-in-law
  certainty: Confirmed family relationship via marriage; personal meeting only where recorded
- person: '[[Worlds/Astodan/People/Wonder|Wonder]]'
  type: Sister-in-law
  certainty: Confirmed family relationship via marriage; personal meeting only where recorded
- person: '[[Worlds/Astodan/People/Dawn|Dawn]]'
  type: Horse companion; primary caretaker
  certainty: Confirmed; left safely at Western Border Gate S81
- person: '[[Worlds/Astodan/People/Dusk|Dusk]]'
  type: Shared caravan horse companion
  certainty: Confirmed; left safely at Western Border Gate S81
aliases:
- Diane Aceso Quest
- Diane Quest
summary: Life cleric of Apollo and Stars druid, raised by Gavin; wife of Weary, biological daughter of Auriel Tabbris and
  Joseph Caldwell.
image: '[[z_Assets/Sands of Desolation/Diane Quest.png]]'
tags: []
party: Material Plane
attitude: Helpful
---
# Diane

> [!fas-infobox] ✧ Party Member Overview
> ```dataviewjs
> const portrait = dv.current().image;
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
>
> **Player:** `VIEW[{player}]`
>
> **Race:** `=this.race`
>
> **Class:** `$= (() => { function formatPartyClass(character) { const list = value => value == null ? [] : (Array.isArray(value) || dv.isArray(value)) ? Array.from(value) : [value]; const text = value => value == null ? "" : typeof value.markdown === "function" ? value.markdown() : String(value).trim(); const present = value => { const s = text(value); return s !== "" && s.toLowerCase() !== "null"; }; const knownSubclass = value => present(value) && text(value).toLowerCase() !== "unknown"; const classes = list(character.class); const subclasses = list(character.subclass); const classText = classes.filter(present).map(text).join("; "); const subclassText = subclasses.filter(knownSubclass).map(text).join("; "); if (!classText) return subclassText ? "Subclass: " + subclassText : "-"; if (!subclassText) return classText; if (classes.length === subclasses.length && classes.every(present)) { return classes.map((value, i) => text(value) + (knownSubclass(subclasses[i]) ? " (" + text(subclasses[i]) + ")" : "")).join("; "); } return classText + " (Subclasses: " + subclassText + ")"; } return formatPartyClass(dv.current()); })()`
>
> **Level:** `VIEW[{level}]`
>
> **Party:** `=this.party`
>
> **Status:** `INPUT[inlineSelect(option(Active), option(Away), option(Departed), option(Retired), option(Missing), option(Presumed Dead), option(Dead), option(Player Departed), option(Unknown)):status]`
>
> **Home:** `=this.home`
>
> **Last Known Location:** `=this.location`
>
> **Aliases:** `INPUT[inlineList:aliases]`

## Description

**Level history (OOC):** Starting level 9 (Session 0–1); historical level 13 at the Session 37 reconstruction checkpoint, based on shared party progression. Original character plan establishes level 9. Working level 14 at Batch 14 (exact award session unverified).

At the start of Sands of Desolation, Diane was a **level 9 character (Life cleric 7 / Stars druid 2)**, according to the original character plan.

Diane Aceso Quest was raised in [[Sun Home]], a sub-kingdom of [[Sirvanna]] whose Sun Religion venerates Apollo. She is a Life Domain cleric with two levels in Circle of Stars druid. Her druid training includes *Goodberry*, which she combines with her cleric abilities.


## Appearance & Personal Details

The original illustrated character reference (undated within the recovered document) depicts Diane with **blonde hair and blue eyes**, with burn scars on her **neck, shoulder, and hip**. Her battle-worn armor mixes leather and iron with red, orange, and gold Apollo imagery; she wears a linear sun holy symbol, carries a mace, and bears a shield marked with a sun and an eye. These are design descriptions from the historic notes, not proof that every detail was already present in Session 1.

Her recorded hobbies include historical/non-fiction reading, board games, puzzles, journaling with sketches, gardening, and knot-tying. Expressions she uses include *By the Sun* and *May the sun light your way*.

*Source: original Google Docs information sheets, pp. 5–6.*

## Background & History

Diane's original notes list **[[Helm|Meridian]]** as her hometown. They place Meridian in [[Sirvanna]], but do not establish whether the dragon-damaged village is Meridian itself.

Diane was adopted at a young age by [[Gavin Aceso]] and grew up relatively sheltered. She aspired to serve as a cleric, strengthened by her connection to the sun and Apollo.

A dragon attacked her village, burning large parts of it and severely burning Diane. The attack left visible scars and profound trauma. The original account did not identify the dragon. Later memories suggest the red-and-black two-headed dragon; the precise identity and motives remain unresolved. Gavin Aceso is her adoptive father; Auriel Tabbris, a Solar of Apollo, and Joseph Caldwell are her biological parents. Their relationship beyond shared parentage is not established.

Before the original Astodan-series campaign, Diane met [[Weary]] at a tavern. They began traveling together, bringing her into a wider world she had previously experienced only in limited ways.


## Personality & Motivations

Diane begins this history with a sheltered perspective and fear rooted in her experience of the dragon attack. Her faith and desire to heal are important to her identity. The old character description portrays her as kindly and straight-laced, with a comforting bedside manner, an unease around fire, and a sense of humor brought out by Weary. These are undated design notes, not a claim about her character growth in Session 1. Her relationship with Weary develops from companionship into a mutual commitment to protect each other. Do not assume her later confidence, beliefs, or healing from trauma were already established at the start of the campaign.

She advocates caution before approaching the Red Queen, attempts to contact [[Queen Isabel]] through [[Sending]], and assesses her companions’ illness and the horses’ distress.

Continues prioritizing her companions’ safety and healing even when the arena layout prevents her from reaching them.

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






### Before the first campaign

Raised in [[Sun Home]] by her adoptive father [[Gavin Aceso]], Diane trained as a cleric of Apollo. A devastating dragon attack scarred her physically and emotionally. She eventually met [[Weary]] in a tavern and traveled with him.

### First Astodan-series campaign

Diane and Weary were among those sent into [[Resurgence|the Resurgence]] to stop another demon-summoning ritual. Weary carried a sword containing the malicious entity [[Havoc]], but its influence was kept from Diane by Havoc itself; whether Diane later learned the full truth is not established by this account. At the confrontation with [[Warrick]], the ritual instead produced massive necrotic spires across the world.

### Between campaigns — roughly one year

Diane and Weary remained together, married, and spent time in [[Sun Home]]. Their traveling home, the [[Aceso Aid]] caravan, may have been given to them after their marriage; the timing is the player's tentative recollection (2026-11-05), not a dated event. They traveled to [[Tangambalanga]] when correspondence from Weary's parents abruptly stopped. Finding his family missing, they searched unsuccessfully before being summoned to [[Isabel's Castle]]. The disappearance was **unresolved when Sands of Desolation began**.

See [[Campaigns/Sands of Desolation/Session Journal/Session 0|Session 0]] for the shared chronology. History comes from the player's retrospective account (2026-11-05), enriched by the original Google Docs information sheets (especially pp. 5–6, 38, 43, 46). Since the recovered document was maintained during later sessions, not every undated design detail can be placed precisely before Session 1.

- **[[We Give a Celestial a Piss Kink]] (Session 4) — Tower approach:** Diane restrained [[Weary]] when he tried to join the antics at the concealed [[Radiant Idol]] pedestal. She interpreted a Celestial inscription suggesting the prisoner was bound until someone desired its worth.
- **[[Battle for the Bulge]] (Session 5) — The eye:** In the middle tower, Diane alone saw a **moving golden eye** following the group along the ceiling. Other companions could not perceive it. She also felt an overwhelming, frightening presence toward the central tower; she eventually continued after a companion helped calm her. The eye disappeared near Gideon's chamber. Its relationship to [[Gideon]] remains an [[The Golden Eye of Icarus|open mystery]], not a confirmed identification.
- **[[A Second Session has Hit the Towers]] (Session 6) — Escape and the road:** [[Weary]] teleported Diane across a broken bridge, and later twinned *[[Polymorph]]* transformed them both into giant owls to rescue falling companions. Diane suggested heading toward the [[Dwarven Forge]] to seek [[Drax]] before attempting the [[Luciferian Caldera]]. She told the group about the earlier rose-masked woman's encounter, without confirming the woman's identity.
> [!note]- Private memory — S6
> - **Session 6 — Private vision:** During the cave watch, Diane experienced a terrifying vision of her childhood village burning, including her mother's death and her father's rescue of her. [[Weary]] comforted her afterward. Diane later prayed to Apollo and felt reassured. This is a revisiting of her past, **not evidence of another present-day attack**.

> [!warning]- ✧ Reconstruction provenance (OOC)
> The golden eye's controller is not identified in the recordings. Diane's traumatic memory is her individual experience; do not assume the party witnessed it or that the vision resolves ambiguities in the older pre-campaign biographies. Evidence: B07–B10 and the approved Sessions 4–6 journals.

> [!note]- Private S11 dream and recovered memory
> - **[[Amorphous Dreams]] (Session 11):** Dreamed of the rose-masked woman, later named **[[Pleasure]]** to Diane by [[Thrax]]. In a separate private conversation, Thrax helped Diane recover a childhood memory of a **red-and-black, two-headed dragon** destroying her home. [[Gavin Aceso]], her adoptive father, carried her from the danger. The dragon's identity and the original cause of her memory seal remain unverified. Neither this private encounter nor the identification of Pleasure automatically becomes party-wide knowledge.
- **[[We Meet the Fox]] (Session 12):** During a later camp watch, Diane broke [[Weary]]'s enchantment using *[[Dispel Magic]]* and suffered her own frightening dragon-related vision. She expressed doubts about the memories recovered with [[Thrax]]. In a private conversation [[Arthur Morgan|Arthur]] revealed to Diane and Weary that he and [[Damien Castellanos|Damien]] were distinct consciousnesses sharing one body. Do not generalize this secret to the whole party.

- **[[We find Thornwick's Son]] (Session 13):** Her second *[[Scrying]]* attempt revealed [[Thornwick]]'s son alive in an unidentified castle, in the company of an intelligent winged undead. The undead detected and destroyed the scrying sensor. After entering [[The Wastes|the Wastes]], Diane struggled to channel stronger divine magic but could still cast [[Goodberry]]. She recognized the augmented undead as similar to enemies encountered with [[Weary]] on the approach to [[Resurgence|the Resurgence]] in an earlier campaign (retrospective recollection).
- **[[The Session of Surge]] (Session 15):** Helped keep [[Weary]] alive when a Wild Magic surge gave him gills and prevented him from breathing air. She cast [[Cure Wounds]] during the emergency in [[New Phyrexia]].

- **[[A Deal Broken]] — First message in New Phyrexia:** As Diane and the party left [[Graves Hellborne|Graves]]’s meeting room, [[Pleasure]] approached to meet him and **Pleasure personally slipped a physical note into Diane’s pocket** (player-confirmed clarification). It referred to her home, [[Sun Home]], and suggested a future encounter. Diane alone could read its contents; it appeared blank to [[Noisy Owlbear]]. Pleasure is the known **deliverer**, but whether she authored the note remains unconfirmed.
- **[[A Deal Broken]] — Second message at the Foo Fighter boundary:** Diane received a **direct mental warning** not to trespass as the storm failed to cross into Foo Fighter territory. The warning was distinct from the physical note; its sender and actual spell remain unknown in-character.
- **[[Session of Nat 20s]]:** Traveled into Foo Fighter territory and encountered the aftermath of the Outskirts settlement massacre; the attacker’s identity was not established by the party.

> [!warning]- ✧ Player-only lead about the boundary warning
> The player recalls OOC DM hints naming **Skeletor**, his older dragon-like brother **Anuberath**, and younger brother **Asriel** as major antagonistic figures. The player **believes Anuberath may have delivered the boundary warning**. This is not a confirmed sender identification and was not known to Diane in-character. The hints do not connect either brother to Pleasure’s separately delivered physical note.

- **[[Travel & Lore for Weary]] (Session 19):** Stayed outside [[Narci]]'s grove with [[Weary]] and [[Warrick]] during the brothers' uneasy reunion.
- **[[Into the Fiery Butthole]] (Session 20):** Was among those drawn toward [[Havoc's Sword]] in the [[Luciferian Caldera|Caldera]]. [[Weary]] used *[[Hold Person]]* on her in the escalating conflict.
- **[[A Mound of Flesh]] (Session 21):** Healed [[Weary]] and [[Grayson]] after the mound was destroyed. The extent of any lingering sword influence is not documented.

- **[[Away to the Caldera!]]:** After the interrupted rest in [[Cinderfang]]'s former lair, continued with the group through the [[Luciferian Caldera|Caldera]]. She was deeply distressed during the confrontation with the dragon.
- **[[Free of the Sword]]:** Remained with [[Weary]] and [[Jonks]] while another group investigated the obelisk.
- **[[A Soul of Light]]:** Rejoined the others and questioned [[Worlds/Astodan/People/Luz|Luz]] about her memories, family and safety. Considered *[[Speak with Dead]]*, but the magic did not apply to a non-corpse. Her religious insight was notably strong, without a definite recorded revelation.

- **[[Infinidungeon Explorers]] (Session 29):** Held back during the [[Dracohydra]] fight; the notes’ “D-word” reference is ambiguous.
- **[[A Rest Before Battle]] (Session 32):** Prayed to Apollo for strength. Experienced flashes of childhood and a vision of her village burning while pushing past [[Modify Memory]]; exact recovery and completeness are unknown. See [[Diane’s Altered Memories]].

- **[[A Whole Thang]] (Session 34):** Travels with the party into [[Sirvanna|Sirvana proper]].

- **[[Into Sirvana]] (Session 35):** Meets [[Ozzy]] in the outer cities.

- **[[Death of a Wanderer]] (Session 36):** Attempts unsuccessfully to revive [[Noisy Owlbear|Owlbear]] (likely [[Revivify]]), casts [[Speak with Dead]] on him and learns [[Isabelle]] is the key to the [[The Spirit Walk|Spirit Walk]]; researches Isabelle and [[House Belladonna]] in a library. Accompanies [[Thrax]] to the [[Mechanical Wonders]] guild hall.

- **[[Burn that shit]] (Session 38):** Recognizes [[Thrax]]’s roar as the one she heard when her home burned; she tentatively recalls realizing his responsibility. Disclosure and definitive proof remain unknown.

- **[[Highlander Rules]] (Session 40):** A priest requests help finding a missing token or amulet. [[Locate Object]] reveals [[Ozzy]] took it. Following a confrontation involving her dragon trauma, Diane summons the guards.

- **[[We Invent Consent]] (Session 42):** Present by established joint-player attendance convention; the company seeks allies in Goldsmare.

- **Session 40 supplemental clarification:** Escapes the ball combat with Weary; the pair evacuate Arthur’s shared-body companions using Dimension Door. They later learn Evil Owlbear attempted to turn Thornwick and Damien against them; the attempt fails.

- **[[We Forget Consent]] (Session 43):** Contacts Gavin; discussion of a stolen pendant raises an uncertain connection to her mother.

- **[[Touching Kona's Wood]] (Session 44):** Learns Auriel Tabbris is her biological mother and reaches [[Helm]].

- **[[The Meetings Keep Dragon On]] (Session 45):** Gavin acknowledges sealing traumatic memories with Modify Memory and restores them. She remembers Auriel, a Solar, carving a pendant and dying while defending her against a corrupted twin-headed dragon. Gavin recalls her missing biological father’s name began with J. Diane gains immunity to being frightened by dragons; see [[Diane’s Altered Memories]].

- **[[Perserverance]] (Session 46):** The summit is attacked by the twin-headed dragon; the player believes it is the same creature as the one from her childhood. Individual actions and further family revelations are not recovered.

- **Batch 13 supplemental confirmation:** [[Joseph Caldwell]] is Diane’s biological father; the connection was learned by this historical period, but the precise scene is not recovered. See [[Diane’s Biological Father]]. The pendant, possible marriage and Lunitari’s reasons remain unresolved.

- **[[When you mess with the Bean]] (Session 48):** Returns to active participation at Helm during the Avatar of Death encounter.

- **[[The Whole Burrito]] (Session 49):** Visits [[Drinkie Pad]] with [[Weary]] and [[Wynn|Wynn Vozen]]; meets [[Worlds/Astodan/People/Pong Lenis|Pong Lenis]] and hears of [[Cascade]].

- **[[Code Names for Gay Sex]] (Session 50):** Frees Dawn and Dusk from the burning [[Aceso Aid]], extinguishes the interior, heals companions and confronts [[Jonks]] and [[Thornwick]] about the damage and the wishes.

- **[[Campaigns/Sands of Desolation/Session Journal/Pong Lenis|Pong Lenis]] (Session 51):** Locates the horses nearby, helps arrange repairs and examines [[Pink Resin]]; touches the affected wood without an immediate observable effect. Purchases a grounding anchor for **2 GP**.

- **[[Lore Galore]] (Session 52):** Explains her wish to support [[Weary]] in finding his family (see [[Find Weary's Family]]). Helps persuade him to relinquish the cursed coins, recalls the Fox’s earlier interference and asks [[Narci]] about the delivery obligation to [[Queen Isabel]]. Learns the reported history of the engine, greater forces and Fox; witnesses the siege preparations at [[Gaia's Cradle]].

- **[[Let us Battle!]] (Session 53):** Restrains a siege tower with Entangle.

- **[[The Battle Rages On]] (Session 54):** Falls during the northern assault and subsequently returns to her feet.

- **[[Bring Back Bang!]] (Session 55):** Dominated by a Radiant Idol; later casts Heal on [[Weary]]. No lasting condition confirmed.

- **[[Thornwick Fingered Gideon... TO DEATH!!!]] (Session 56):** Present at the final battle under the established player attendance convention; individual actions unknown.

- **[[The Gay Clicker]] (Session 57):** Assigned to the Material Plane party at the formal split; all characters advance to **level 16**.

- **[[All the Homies love Garth the Guild Guard]] (Session 58):** Travels with the Material Plane party to the Griffin Empire and stops in Bloomsburrow.

- **[[Diamonds are a Girl's Best Friend]] (Session 59):** Participates in the shopping and lore encounters in Crownsburrow.

- **[[All the Homies love Garth the Guild Guard]] (Session 58):** Receives two customized undead-slaying arrows and apparently the Robe of Useful Items; robe possession independently corroborated in Session 59.

- **[[Diamonds are a Girl's Best Friend]] (Session 59):** Purchases an Abjuration Revival Diamond for **600 gp** (six gems) and Molten Bronze Skin for **250 gp**; receives a refined beholder pint and unidentified blue potion. Breastplate form tentative.

- **[[Collin Fucks Me In-Game]] (Session 62):** Defends the group during Collin’s attack, then consumes her Scroll of [[True Resurrection]] to restore Weary. Their soul-merging condition ends; she remains wary of Jimminey following his possessed attack.

- **[[Hit the Ground Running]] (Session 68):** Travels from Tangambalanga to Griffin Home, resists the red moon’s hallucinations, observes tensions among the guards and witnesses [[Biara]]’s revelation.

- **[[Omnomicon Question Session]] (Session 68.5):** Prompts [[Weary]] to ask the [[Omnomicon]] which kingdoms most need their help; hears reports of Astofen’s receding sea and the Gilded Lands’ emptying necropolis. Exact location unverified.

- **[[Corrupted Castle Calamity]] (Session 69):** Charmed by Biara and compelled to attack [[Jimminey]] with Guiding Bolt and Spiritual Weapon.

- **[[What Goes Up, Must Come Down]] (Session 70):** Charm ends; casts Divine Word, banishing four Black Guards for 24 hours, and heals Weary for **70 hit points**. Locates Queen Isabel using Alaric’s borrowed necklace. Receives Biara’s [[Broken-Heart Locket]] and [[Isabel’s Family Tree]].

- **[[Telephone with Emily (Missed Session)]] (Session 71):** Accompanies Isabelle and Weary by narrative arrangement during the queen’s briefing; no individual actions established.

- **[[Old Friends, New Allies|Old Friends, New Allies]] (Session 79):** Helps the two Hell Knight brothers escape the capital. Returns to Sparrow, reunites with Qhira and buys supplies and cart upgrades. Trades her velvet cloak and silver dagger previously used against Joseph Caldwell for two sets of studded leather horse armor.

- **[[All's Well That Ends Well]] (Session 80):** Meets Arthur’s adoptive father [[Stan Callahan-Morgan]] at [[Arthur's Family Farm]]. Signs a magical promise to find and bring Arthur home if he survives; [[Weary]] signs as collateral. A **[[Arcana]] check of 21** establishes it is not fiendish; penalties unspecified.

- **[[Penny in the Air...]] (Session 81):** Dispel Magic removes Weary’s gills; participates in construction and aerial rescue.

- **[[The Penny Drops]] (Session 82):** Recognizes Weary within the hostile dragon and refuses to attack him. Removes his blindness using Lesser Restoration; survives the descent.

- **[[Daniel's Last Session]] (Session 83):** Finds existing Forbiddance, establishes Private Sanctum; Regenerate fails to save Wasabi as dark tendrils envelop him.
> [!note]- Private observation — S84
> - **[[Anyone and Everyone]] (Session 84):** Uses Aura of Vitality scroll and Goodberry to heal companions. Privately observes Everyone glowing faint blue when she heals and shares that observation with Grayson, not the entire party. The table clarifies Blessed Healer and Guidance; healing transfer is unverified.
- **[[The Scales Tip]] (Session 85):** Recognizes holy souls departing for Elysium, investigates library and shrine, confirms boiling blood and notices the shifting scales.

- **[[Mother's Wrath]]** — Warns the party after identifying an empty [[Elixir of Undeath]] bottle by Veldrin’s pie; the contamination remains suspected. Uses seventh-level Spirit Guardians and Starry Form (Dragon), but the priest repeatedly paralyzes her. Recovers before the final victory. Advances to **level 17** with the Material Plane party.

- **[[Krack a Lackin]] (Session 89):** Receives Damien’s plea through her sending stone; Arthur, Damien and Soren are reportedly held in the Pirate Kingdom. Promises to come as soon as possible; no location within the kingdom or rescue route established.
- **[[Experimental Gloryholes]] (Session 90):** Attempts to heal and resurrect a creature mimicking Gavin; survives its attack. Sends Gavin a message expressing her love and asking how he is doing; no reply yet.

- **[[Campaigns/Sands of Desolation/Session Journal/Lich, Please|Lich, Please]] (Session 91):** Casts fifth-level Aid before the fight (**25 HP** for each of three targets as adjudicated) and ninth-level Spirit Guardians while in Dragon Starry Form. Healing contributed substantially to the watchers’ **292 HP** pool. Assists Weary with the post-session crystal investigation and emphasizes the need to rescue Arthur, Damien and Soren.

### Early encounters and family continuity
- S3: [[Drax]] tends Diane’s wound and leaves a sigil; S7 enchantment encounter is not fully resolved until S12. The private S11 Thrax/Pleasure encounter and memory recovery remain limited to Diane’s knowledge. Drax/Thrax and combined Cerax are linked forms, not three interchangeable witnesses. The deliberate later Helm summit attack is separate from her childhood recollection.
- S6, S32 and S38: traumatic vision, recovered fragments and recognition of Thrax's roar are distinct developments; S44 confirms Auriel as mother and S45 Gavin confirms sealing/restoring memories. The precise restoration spell, full pendant identity, final words and possible second adult in the flashback are not independently established. Joseph's absence from a recovered memory does not prove he was the other adult. S47 survival report does not establish his current whereabouts.
- S62: the unsuccessful Divine Intervention request is not evidence Apollo refused; the subsequent intervention is attributed to Phoebe's deity. True Resurrection consumed the scroll, restored Weary and ended their soul pairing. S80 the contract to find Arthur is magical, non-fiendish on Diane's check; unknown penalties, Weary collateral.
- S81: Dawn and Dusk were deliberately left at the Western Border Gate when the balloon was constructed to keep them safe (owner clarification); no confirmed retrieval. Diane has no companion named Moana and cannot cast Find Familiar.
- S89–90: Damien's plea reports all three alive and in danger in the Pirate Kingdom; no exact prison location. The mimic of Gavin is not Gavin. Her message to the real Gavin has no recorded reply.

## Additional Details

> [!warning]- ✧ Out-of-Character Knowledge
> The pre-campaign history is based on a retrospective player account. Preserve the order in which later-session information becomes known; do not backfill future reveals into Session 1. Do not assume Diane knew about Havoc while Weary was magically prevented from telling her.

> [!note]- Additional character art
> **Diane and Weary**
> ![[z_Assets/Sands of Desolation/Diane and Weary.jpg|360]]

### Unique Abilities

**Build (OOC):** Life Cleric 15 / Circle of Stars Druid 2, total level 17 (S88; owner-confirmed in Stage 3 Pass 8); original Cleric 7 / Druid 2, level 9. The [[Reconstruction/Sands of Desolation/Sources/DM & Player Clarifications/2026-12-19 Diane - Character Sheet.pdf|December 19 character sheet]] identifies Variant Human and lists stable class features and feats. See [[Diane - Character Reference]] for detailed actions, feature limits and the dated sheet snapshot, including the owner-confirmed Constitution saving throw of **+9** (the archived sheet’s +2 display is incorrect).
- Life healing rulings: [[Campaigns/Sands of Desolation/Other/Blessed Healer - Active Spell Healing|Blessed Healer - Active Spell Healing]]; [[Campaigns/Sands of Desolation/Other/Guidance - Two Uses|Guidance - Two Uses]]. Starry Form Dragon protects concentration but not all Constitution saving throws; also has Archer and Chalice forms.
- S45 immunity to being frightened by dragons is established; do not generalize to all fear. Separate historical item spell uses and live resources from permanent build.

### Inventory

- [[Campaigns/Sands of Desolation/Other/Omnomicon|Omnomicon]] — shared access shown; specific current custody not established. Amulet of the Devout +2 and Sentinel Shield listed on the Dec 19 sheet (dated supplemental equipment; see personal reference).

- [[Campaigns/Sands of Desolation/Other/Diane's Robe of Useful Items|Diane's Robe of Useful Items]] (confirmed S59); ten additional patches remain attached: two rowboats, silver coffer, iron door, two bags of 100 gp, random spell scroll, window, pit, portable ram. Gem patch spent; three diamonds and one other gem remain.
- [[Campaigns/Sands of Desolation/Other/Abjuration Revival Diamond|Abjuration Revival Diamond]] and [[Campaigns/Sands of Desolation/Other/Molten Bronze Skin|Molten Bronze Skin]] (breastplate tentative).
- [[Campaigns/Sands of Desolation/Other/Luminous War Pick|Luminous War Pick]] — historical identification S59; mechanics documented on the Dec 19 sheet.
- **One pint** of [[Campaigns/Sands of Desolation/Other/Beholder Piss|Beholder Piss]] and [[Campaigns/Sands of Desolation/Other/Zorth's Unidentified Blue Potion|Zorth's Unidentified Blue Potion]].

- Scroll of [[True Resurrection]] — consumed restoring [[Weary]] in Session 62; no longer available.

**New custody (S70):** [[Campaigns/Sands of Desolation/Other/Broken-Heart Locket|Broken-Heart Locket]] and [[Campaigns/Sands of Desolation/Other/Isabel’s Family Tree|Isabel’s Family Tree]]; neither item’s full significance is yet established.

**Session 79 inventory update:** 30 iron spikes (**3 gp**), arcane portable ram (**10 gp**), two flasks of holy water, shovel, sledgehammer and cheese wheel; two sets of horse armor acquired by barter, velvet cloak and silver dagger surrendered. Cart spikes installed. Weary retrieves one **100 gp** patch from a Robe of Useful Items; ownership of the robe used in this scene is not independently established here, so no specific patch count is decremented. Owner confirms separate robes, each with its own inventory (Dec 19): [[Campaigns/Sands of Desolation/Other/Diane's Robe of Useful Items|Diane's Robe of Useful Items]] and [[Campaigns/Sands of Desolation/Other/Weary's Robe of Useful Items|Weary's Robe of Useful Items]]. Horse companion progression approved; exact level pending.

**S84–85 inventory:** Aura of Vitality scroll consumed. Acquires scrolls of [[Inflict Wounds]], [[Harm]], and [[Gentle Repose]]; fourth unidentified scroll given to Grayson. See [[Campaigns/Sands of Desolation/Other/Blessed Healer - Active Spell Healing|Blessed Healer - Active Spell Healing]] for the campaign ruling.

**S89 inventory:** Six healing potions from the Necropolis medical station; exact potency unspecified.

> [!warning]- Stage 2 — restricted supplemental evidence
> Retrospective clarification: the warning at the Foo Fighter border was direct mental communication and **not** the spell Sending. It is distinct from Pleasure’s physical letter; sender and precise mechanism remain unknown.

> [!warning]- Private supplemental evidence — Diane
> Emily’s Discord response dated October 5, 2025 records Diane’s **Insight check of 20** regarding Rose’s remarks about sins and helping her friends. Diane believed Rose referred to losing her companions to slavery under Ingrail, but sensed an undertone that made her question whether Rose was digging into something deeper. This is Diane’s private impression, not proof Rose knew her earlier history. The source date is not necessarily the original encounter date.

**S91 inventory:** The two undead-slaying arrows expended by Veldrin are no longer available. See [[Campaigns/Sands of Desolation/Other/Arrows of Undead Slaying|Arrows of Undead Slaying]] for uncertain earlier transfer/batch continuity. *Source: [[Reconstruction/Sands of Desolation/Live Session Records/Session 91 - Reconstruction Record|Session 91 reconstruction record]].*
