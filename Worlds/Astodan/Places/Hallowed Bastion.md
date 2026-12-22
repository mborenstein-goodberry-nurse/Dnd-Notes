---
type: Place
date: 04-23-2026
world: Astodan
tags: []
attitude: Hostile
summary: 'Guarded sunken necropolis with planar boundary, regenerative dungeon, undead experiments and soul-powered apparatus. False lich defeated in S91; true Xerac and expected army unaccounted for.'
status: Active
campaigns:
  - Sands of Desolation
locationType: Large City
statusAsOf: "[[Lich, Please]]"
parentLocation: "[[Gilded Lands]]"
map:
location:
mapmarker:
aliases:
  - Necropolis
image:
---
# Hallowed Bastion

> [!fas-infobox] ✧ Place Overview
> ```dataviewjs
> const image = dv.current().image;
>
> if (image) {
>     const path = image.path ?? String(image).replace(/^\[\[|\]\]$/g, "");
>     const file = app.metadataCache.getFirstLinkpathDest(
>         path,
>         dv.current().file.path
>     );
>
>     if (file) {
>         const container = dv.el("div", "");
>         const img = container.createEl("img");
>         img.src = app.vault.getResourcePath(file);
>         img.style.width = "100%";
>         img.style.height = "auto";
>         img.style.borderRadius = "4px";
>     }
> }
> ```
>
> *`=this.summary`*
>
> **Location Type**
> `INPUT[inlineSelect(option(Unknown), option(Site/Monument), option(House), option(Shop), option(Manor/Castle), option(Camp/Outpost), option(Small Village), option(Large Village), option(Small Town), option(Large Town), option(City), option(Large City), option(City-State), option(Sub-Kingdom), option(Kingdom), option(Continent), option(Other)):locationType]`
>
> **Map Marker**
> `INPUT[inlineSelect(option(null, Unknown), option(Capital), option(Settlement), option(Landmark), option(Region/Nature), option(Danger), option(Camp/Outpost)):mapmarker]`
>
>
> **Status**
> `INPUT[inlineSelect(option(Unknown), option(Active), option(Abandoned), option(Destroyed), option(Ruined), option(Occupied), option(Other)):status]`
>
> **Status As Of:** `=this.statusAsOf`
>
> **Attitude**
> `INPUT[inlineSelect(option(Unknown), option(Helpful), option(Friendly), option(Indifferent), option(Mixed), option(Unhelpful), option(Hostile)):attitude]`
>
> **Parent Location:** `=this.parentLocation`
>
> **Map:** `=this.map`
>
> **Aliases:** `INPUT[inlineList:aliases]`


## Description

A large, guarded necropolis in the [[Gilded Lands]], notable for pale stonework, purple roofs, elaborate tombs, and separate burial routes for nobles, game beasts, and people of lesser standing. Will-o'-wisps guided visitors through the grounds, and undead were present; a warforged worker was seen handling a dead basilisk. Corpses of creatures killed elsewhere in the Gilded Lands could be brought here; the site's full purpose and controlling hierarchy were not established by Session 6.

Beneath the necropolis lay a magically enclosed arena used for the Blood Games. Its apparent orderliness during the party's first visit contrasted with the damaged, crumbling condition described as the adventurers left after the tournament. This does **not** independently establish the destruction or abandonment of the entire settlement.

The party identifies this place as the Necropolis in Session 70, describes Xerac as its ruler and recalls body-part replacement practices. Queen Isabel reports undead spilling from it; this is reported rather than a new visit.

The current expedition finds a magically sustained sandstorm around the city, an existing Forbiddance and an apparent planar boundary: inside, the sky remains dark and the exterior is no longer visible. Exact planar arrangement is unknown. Ordinary wisps guide visitors; [[Anyone]] and [[Everyone]] are distinct unidentified watchers. Grayson recalls the first-level grave guides and fourth-level undead laboratory; the party explores Level 2 and Level 3 before reaching the lower laboratory in S90.

The expedition encounters organized patrols, experimental undead, isolated opponents and functioning infrastructure, but surprisingly few inhabitants compared with the site’s historical corpse collection and Grayson’s recollections of a normally staffed arena. Xerac has not personally confronted the party by S90; Everyone’s S89 report that the master is present in the dungeon remains testimony. The scale, destination and purpose of the apparent emptying remain unresolved; see [[The Emptying Necropolis]].

### Level 2 — observed areas
- Pristine crossroads and concealed gelatinous-cube cleaner room; magical doors can switch between Knock and Arcane Lock with raw energy. Walls and doors regenerate in place, but detached fragments do not.
- Four labelled tombs: Heart, Mind, Body, Soul; inscription Anyone above a doorway. Contents and relationship to the watcher unknown.
- Organ Storage/Collection: blast door and raised walkway flanked by enormous purple crystals; their function and relationship to the death gems unknown.
- Two Danse Macabre chambers with spires bearing [[Death Gem]]s; commands can control undead and direct them to the arena. Both embedded gems destroyed in S85. The first releases a vortex of souls and frees Grayson from the command; Diane identifies holy souls from the second departing toward Elysium.
- Trapped bridge, shrine with Xerac’s statue holding scales, library, boiling-blood cauldron and spiral stairs downward. Shelving abjuration appears triggered; scales shift for unknown reasons.

### Level 3 — gladiatorial grounds (observed S86–89)
- Cavern with abandoned western-style settlement, three routes and three inscribed obelisk-like buildings. Fenced pastures with green-flamed metal posts generate a containment barrier; breaking a post opens it. Harvested metal does not visibly regenerate. Ol’ Betsy reappears as a shadow amalgamation and assimilates Weary before radiant damage disperses it.
- Underground lake with deteriorating bridges and unstable central support; the undead kraken is identified and later transformed by Phoebe’s deity. Qhira escapes a kraken-like creature using *Fly* through her Wizzened Apparatus (Ben’s retrospective account) and reaches the forge. Exact identity of that creature and whether she entered the water are not established; see [[Dying for Pie]] and [[Reconstruction/Sands of Desolation/Production Supplemental Updates/2026-12-21 - Production Supplemental Update|December 21 Production supplemental update]].
- Forge with warm metal, mining tools, transport equipment, chain elevator and Great Pit (approximately 500 feet deep); the manufacturing process is partially understood after S89. Everyone promises an explanation of regenerative stone.
- Two coliseums connected to underground beast storage, per Grayson. Former guards, spectators, vendors and bookmakers largely absent. Fresh pie and croissant among spoiled goods; empty [[Elixir of Undeath]] bottle discovered. Pie contamination suspected, not confirmed.
- Larger coliseum: metal walls and elevated platforms above stone and sand, ethereal skeleton audience, six black-metal restraints holding Leshy. Radiant attacks break restraints and release necrotic vapor. Modified bear-like beast (Blitzbone) and basilisk (Death Gazer Gore). Undead priest uses gathered skeleton souls to revive them (50 and 34 reported), inflicts paralysis with soul blades, and becomes a flaming skull on death. All three defeated by S88; Leshy is freed. In S89 Phoebe removes an undead parasite from Leshy’s core; the damaged tissue cannot be restored, and his maximum HP loss is permanent (see [[Leshy]]). No verified statblocks.

- **Regenerative masonry:** A check of **26** establishes necrotic regeneration based on undead rebirth; contiguous material of the same type and origin can repair itself. Detached pieces cannot regenerate on their own.
- **Infusion Forge:** Suspended hammer, anvil, quarry, tanks supplied by the aquatic exhibit, essence-infusing runes and lever. The tanks are supplied by the aquarium. Later player clarification identifies an additional arcane contribution by the undead kraken besides the water; exact transmission, nature and necessity remain unknown. The recovered [[Necrotic Infusion Hammer]] and [[Necrotic Infusion Scroll]] work together; the large forge emits a shockwave on activation, destroys the bone/wood samples and erases some scroll inscriptions. The lever operator is protected by an aura. A **20 Investigation** check indicates dead or infused material, ritual setup and substantial magic are needed. Complete manufacturing process unverified.
- **Aquatic exhibit:** Phoebe’s deity enters and transforms the undead kraken, which shatters the containment structure. Flooding blocks the previous route to the unexplored portions, including the second arena and obelisks. No conclusion that the entire floor is destroyed.
- **Rest area:** Ordinary repair smithy, medical station (six healing potions recovered), junction with freight elevator and spiral stairs down to Level 4.

### Level 4 — laboratories (observed S90–91)
- **Entrance:** Iron locked door with Xerac and Skeletor shrines. Statues contain magical energy derived from corrupted faith of deceased souls, used for ritual, infusion and experimentation. Grayson infuses his flintlock.
- **Disinfection chamber:** 45-foot by 5-foot bridge across a pit, large purple death crystals and wall apertures. Unauthorized passage triggers necrotic magic resembling Finger of Death and an unidentified bright light requiring a Wisdom save in Grayson’s case. Grayson’s former authorization is revoked. Undercommon runes permit passage; party destroys the crystals. Freight elevator route unverified.
- **Containment corridor:** Six numbered experiment cells and an unmarked exit. No. 3 contains blood, bones, torture implements, spent Revivify scrolls and an undead/ooze-like experiment that mimics a loved one (Gavin in Diane’s case); defeated. Anyone says experiments alter life. Five other rooms remain unopened; exact purposes unknown.
- **Hexagonal chamber:** Huge skeletal stone-armored statue with green gemstone eyes and swords. A **30 Arcana** check identifies it as a sacred statue associated with an Eidolon. Neither animation nor combat had occurred at S90 session end; the subsequent manifestation and bypass are recorded below.

- **Shrine junction:** Six-armed statue manifests an Eidolon; gilded shrine to the rear, bone and flesh pits via worn right passage, regal left passage to the throne-room complex. Shrine bypassed; guardian not defeated.
- **Runic doors and containment chamber:** Advanced Undercommon Glyph of Warding apparatus alters access to rooms; Hisirdoux rewrites/bypasses locks. Four necrotic chains restrain a screaming flesh-and-metal experiment with a shattered mind. Door locking mechanism destroyed, chains left intact; Grayson wedges a shovel at the door.
- **Forbidden library and Genitorium:** Long library with introductory necromancy volumes and forbidden texts; wailing souls beyond Genitorium door. Watchers describe the chained creature as an early failed test that demonstrated what was possible. Its exact purpose and creator remain uncertain.
- **Throne room:** False lich resembling Xerac, two undead honor guards, summoned Allips, four elemental containment crystals. Watchers siphon party healing and restore the lich; total **292 HP** of healing amassed. False lich defeated; watchers extinguish and remaining undead collapse/disintegrate. Actual Xerac and expected bulk of the undead army not found.
- **Elemental crystals (post-session):** Undiluted elemental energy in ancient necrotic/interplanar-chaos shells. Grayson breaks a fragment off one crystal, triggering **85 raw arcane damage**; retains [[Necropolis Elemental Crystal Fragment]]. No equivalence to earlier Death Gems or security crystals established.

### Lower levels — testimony
Grayson knows levels 3–4 from past service, usually reached via Xerac’s teleportation. Level 4 contains an undead laboratory and is the usual location of experimental zombies, described by Grayson as having pulsating greenish pustules and protruding bones. They are designed to explode near a threat and spread material that gradually takes over a host and creates additional zombies. Their exact name and mechanics remain unknown; these are campaign-specific observations, not a verified bestiary statblock. Level 3 is directly explored in Sessions 86–89 and Level 4 in S90–91; the experimental zombies specifically described above have not been verified as a standard statblock.

## Notable Locations
```dataviewjs
const current = dv.current();

const children = dv.pages(`"Worlds/${current.world}/Places"`)
    .where(p =>
        p.type === "Place" &&
        p.parentLocation &&
        (
            p.parentLocation.path === current.file.path ||
            String(p.parentLocation) === current.file.name ||
            String(p.parentLocation) === `[[${current.file.name}]]`
        )
    )
    .sort(p => p.file.name, "asc");

if (children.length) {
    dv.header(3, "Locations Within");
    dv.list(children.map(p => p.file.link));
}
```


## People & Organizations
```dataviewjs
const current = dv.current();

const places = dv.pages(`"Worlds/${current.world}/Places"`)
    .where(p => p.type === "Place");

const people = dv.pages(`"Worlds/${current.world}/People"`)
    .where(p =>
        p.type === "Creature" &&
        p.subtype === "NPC"
    );

// Resolve a link or wikilink to a Place Note.
function resolvePlace(value) {
    if (!value) return null;

    const raw = value.path
        ? value.path
        : String(value).replace(/^!?\[\[|\]\]$/g, "").split("|")[0];

    const file = app.metadataCache.getFirstLinkpathDest(
        raw,
        current.file.path
    );

    return file ? places.find(p => p.file.path === file.path) : null;
}

// Determine whether a Place is the current Place
// or one of its descendants.
function getRelation(location) {
    let place = resolvePlace(location);
    const visited = new Set();
    let depth = 0;

    while (place && !visited.has(place.file.path)) {
        if (place.file.path === current.file.path) {
            return depth === 0 ? "Directly Here" : "Within Area";
        }

        visited.add(place.file.path);
        place = resolvePlace(place.parentLocation);
        depth++;
    }

    return null;
}

const results = [];

for (const person of people) {
    if (!person.location) continue;

    const relation = getRelation(person.location);

    if (relation) {
        results.push({
            person: person.file.link,
            location: person.location,
            relation
        });
    }
}

if (results.length) {
    results.sort((a, b) => {
        if (a.relation !== b.relation) {
            return a.relation === "Directly Here" ? -1 : 1;
        }
        return a.person.path.localeCompare(b.person.path);
    });

    dv.header(3, "Last Known Locations");

	dv.table(
    ["Person", "Location", "Relation"],
    results.map(r => [
        r.person,
        resolvePlace(r.location)?.file.link ?? "-",
        r.relation
    ])
);

}
```
```dataviewjs
const current = dv.current();

const places = dv.pages(`"Worlds/${current.world}/Places"`)
    .where(p => p.type === "Place");

const people = dv.pages(`"Worlds/${current.world}/People"`)
    .where(p =>
        p.type === "Creature" &&
        p.subtype === "NPC"
    );

function resolvePlace(value) {
    if (!value) return null;

    const raw = value.path
        ? value.path
        : String(value).replace(/^!?\[\[|\]\]$/g, "").split("|")[0];

    const file = app.metadataCache.getFirstLinkpathDest(
        raw,
        current.file.path
    );

    return file ? places.find(p => p.file.path === file.path) : null;
}

function getRelation(location) {
    let place = resolvePlace(location);
    const visited = new Set();
    let depth = 0;

    while (place && !visited.has(place.file.path)) {
        if (place.file.path === current.file.path) {
            return depth === 0 ? "Directly Here" : "Within Area";
        }

        visited.add(place.file.path);
        place = resolvePlace(place.parentLocation);
        depth++;
    }

    return null;
}

const results = [];

for (const person of people) {
    if (!person.home) continue;

    const relation = getRelation(person.home);

    if (relation) {
        results.push({
            person: person.file.link,
            home: person.home,
            relation
        });
    }
}

if (results.length) {
    results.sort((a, b) => {
        if (a.relation !== b.relation) {
            return a.relation === "Directly Here" ? -1 : 1;
        }
        return a.person.path.localeCompare(b.person.path);
    });

    dv.header(3, "Residents");

    dv.table(
        ["Person", "Home", "Relation"],
        results.map(r => [
            r.person,
            resolvePlace(r.home)?.file.link ?? "-",
            r.relation
        ])
    );
}
```
```dataviewjs
const current = dv.current();

const places = dv.pages(`"Worlds/${current.world}/Places"`)
    .where(p => p.type === "Place");

const people = dv.pages(`"Worlds/${current.world}/People"`)
    .where(p =>
        p.type === "Creature" &&
        p.subtype === "NPC"
    );

// Resolve a wikilink or Dataview link to a Place Note.
function resolvePlace(value) {
    if (!value) return null;

    const raw = value.path
        ? value.path
        : String(value).replace(/^!?\[\[|\]\]$/g, "").split("|")[0];

    const file = app.metadataCache.getFirstLinkpathDest(
        raw,
        current.file.path
    );

    return file
        ? places.find(p => p.file.path === file.path)
        : null;
}

// Follow the parentLocation hierarchy.
function getRelation(location) {
    let place = resolvePlace(location);
    const visited = new Set();
    let depth = 0;

    while (place && !visited.has(place.file.path)) {
        if (place.file.path === current.file.path) {
            return depth === 0
                ? "Directly Here"
                : "Within Area";
        }

        visited.add(place.file.path);
        place = resolvePlace(place.parentLocation);
        depth++;
    }

    return null;
}

const results = [];

for (const person of people) {
    if (!person.origin) continue;

    const relation = getRelation(person.origin);

    if (relation) {
        results.push({
            person: person.file.link,
            origin: person.origin,
            relation
        });
    }
}

if (results.length) {
    results.sort((a, b) => {
        if (a.relation !== b.relation) {
            return a.relation === "Directly Here" ? -1 : 1;
        }

        return a.person.path.localeCompare(b.person.path);
    });

    dv.header(3, "Origins");

    dv.table(
        ["Person", "Origin", "Relation"],
        results.map(r => [
            r.person,
            resolvePlace(r.origin)?.file.link ?? "-",
            r.relation
        ])
    );
}
```
```dataviewjs
const current = dv.current();

const places = dv.pages(`"Worlds/${current.world}/Places"`)
    .where(p => p.type === "Place");

const organizations = dv.pages(`"Worlds/${current.world}/Organizations"`)
    .where(o => o.type === "Organization");

// Resolve a wikilink or Dataview link to a Place Note.
function resolvePlace(value) {
    if (!value) return null;

    const raw = value.path
        ? value.path
        : String(value).replace(/^!?\[\[|\]\]$/g, "").split("|")[0];

    const file = app.metadataCache.getFirstLinkpathDest(
        raw,
        current.file.path
    );

    return file
        ? places.find(p => p.file.path === file.path)
        : null;
}

// Follow the parentLocation hierarchy.
function getRelation(location) {
    let place = resolvePlace(location);
    const visited = new Set();
    let depth = 0;

    while (place && !visited.has(place.file.path)) {
        if (place.file.path === current.file.path) {
            return depth === 0
                ? "Directly Here"
                : "Within Area";
        }

        visited.add(place.file.path);
        place = resolvePlace(place.parentLocation);
        depth++;
    }

    return null;
}

const results = [];

for (const org of organizations) {
    if (!org.headquarters) continue;

    const relation = getRelation(org.headquarters);

    if (relation) {
        results.push({
            organization: org.file.link,
            headquarters: org.headquarters,
            relation
        });
    }
}

if (results.length) {
    results.sort((a, b) => {
        if (a.relation !== b.relation) {
            return a.relation === "Directly Here" ? -1 : 1;
        }

        return a.organization.path.localeCompare(
            b.organization.path
        );
    });

    dv.header(3, "Organizations Based Here");

    dv.table(
        ["Organization", "Headquarters", "Relation"],
        results.map(r => [
            r.organization,
            resolvePlace(r.headquarters)?.file.link ?? "-",
            r.relation
        ])
    );
}
```
```dataviewjs
const current = dv.current();

const places = dv.pages(`"Worlds/${current.world}/Places"`)
    .where(p => p.type === "Place");

const quests = dv.pages('"Campaigns"')
    .where(q =>
        q.type === "Quest" &&
        String(q.status ?? "").trim().toLowerCase() !== "undiscovered" &&
        q.world === current.world
    );

// Normalize regular arrays, Dataview arrays, and single values.
function toArray(value) {
    if (value == null) return [];
    if (Array.isArray(value)) return value;
    if (typeof value.array === "function") return value.array();
    return [value];
}

// Resolve a wikilink or Dataview link to a Place Note.
function resolvePlace(value, sourcePath) {
    if (!value) return null;

    const raw = value.path
        ? value.path
        : String(value)
            .replace(/^!?\[\[|\]\]$/g, "")
            .split("|")[0];

    const file = app.metadataCache.getFirstLinkpathDest(
        raw,
        sourcePath
    );

    return file
        ? places.find(p => p.file.path === file.path)
        : null;
}

// Determine whether a Place is the current Place
// or is contained within its geographic hierarchy.
function getRelation(value, sourcePath) {
    let place = resolvePlace(value, sourcePath);
    const visited = new Set();
    let depth = 0;

    while (place && !visited.has(place.file.path)) {
        if (place.file.path === current.file.path) {
            return depth === 0
                ? "Directly Associated"
                : "Within Area";
        }

        visited.add(place.file.path);

        const parent = place.parentLocation;
        const parentSource = place.file.path;

        place = resolvePlace(parent, parentSource);
        depth++;
    }

    return null;
}

const results = [];

for (const quest of quests) {
    const associations = toArray(quest.places);

    let relation = null;

    for (const value of associations) {
        const match = getRelation(value, quest.file.path);

        if (match === "Directly Associated") {
            relation = "Directly Associated";
            break;
        }

        if (match === "Within Area") {
            relation = "Within Area";
        }
    }

    if (relation) {
        results.push({
            quest: quest.file.link,
            campaign: quest.campaign ?? "-",
            relation,
            status: quest.status ?? "Unknown"
        });
    }
}

if (results.length) {
    results.sort((a, b) => {
        if (a.relation !== b.relation) {
            return a.relation === "Directly Associated" ? -1 : 1;
        }

        return String(a.campaign).localeCompare(String(b.campaign)) ||
            a.quest.path.localeCompare(b.quest.path);
    });

    dv.header(3, "Related Quests");

    dv.table(
        ["Quest", "Campaign", "Association", "Status"],
        results.map(r => [
            r.quest,
            r.campaign,
            r.relation,
            r.status
        ])
    );
}
```
```dataviewjs
const current = dv.current();
const world = current.world;

const mysteries = dv.pages('"Campaigns"')
    .where(p => p.type === "Mystery" && p.world === world);

const places = dv.pages(`"Worlds/${world}/Places"`)
    .where(p => p.type === "Place");

// Normalize Obsidian links and plain wiki-link strings.
function nameOf(value) {
    if (!value) return "";

    if (value.path) {
        return value.path.split("/").pop().replace(/\.md$/, "");
    }

    return String(value)
        .replace(/^\[\[/, "")
        .replace(/\]\]$/, "")
        .split("|")[0]
        .split("/")
        .pop()
        .replace(/\.md$/, "");
}

// Find all ancestors of a Place, including itself.
function ancestorsOf(placeName) {
    const ancestors = new Set();
    const visited = new Set();

    let name = placeName;

    while (name && !visited.has(name)) {
        visited.add(name);
        ancestors.add(name);

        const place = places.find(
            p => p.file.name === name
        );

        if (!place) break;

        name = nameOf(place.parentLocation);
    }

    return ancestors;
}

const results = [];

for (const mystery of mysteries) {
    const linkedPlaces = (() => {
        const value = mystery.places;
        if (value == null) return [];
        if (Array.isArray(value)) return value;
        if (typeof value.array === "function") return value.array();
        return [value];
    })();
    let direct = false;
    let inherited = false;

    for (const linkedPlace of linkedPlaces) {
        const placeName = nameOf(linkedPlace);

        if (!placeName) continue;

        if (placeName === current.file.name) {
            direct = true;
            break;
        }

        if (ancestorsOf(placeName).has(current.file.name)) {
            inherited = true;
        }
    }

    if (direct || inherited) {
        results.push({
            mystery: mystery.file.link,
            campaign: mystery.campaign ?? "-",
            association: direct
                ? "Directly Associated"
                : "Within Area",
            status: mystery.status ?? "Unknown"
        });
    }
}

if (results.length) {
    results.sort((a, b) =>
        a.mystery.path.localeCompare(b.mystery.path)
    );

    dv.header(2, "Related Mysteries");

    dv.table(
        [
            `Mystery`,
            "Campaign",
            "Association",
            "Status"
        ],
        results.map(r => [
            r.mystery,
            r.campaign,
            r.association,
            r.status
        ])
    );
}
```


## Campaign History & Knowledge

- **[[On Death's Door|Session 2]]:** The party crossed the well-kept necropolis. Will-o'-wisps directed them through the burial paths, including the nobles' and game-beasts' sections, and warned them against straying. The party recognized the body of a basilisk they had killed earlier being handled by a worker. [[Falatir]] felt an unexplained pull toward the site. The purpose of collecting the dead remained uncertain.
- **[[Happy Hunger Games!|Session 3]]:** Enslaved contestants were brought back to the Hallowed Bastion for the 18th Blood Games in an underground, magically enclosed arena. The party fought Susie the Desecrator; historical notes and the following session's recap establish that a lich, later identified as [[Xerac]], destroyed a hydra. His authority over the necropolis was not established.
- **[[We Give a Celestial a Piss Kink|Session 4]]:** After the Blood Games, [[Falatir]] accepted [[Xerac]]'s after-death soul-and-service bargain in exchange for a shard. Xerac offered the survivors release if they took [[Grayson]], [[Krieg]], and [[Cain]] with them; the company recovered its belongings and departed the crumbling Hallowed Bastion at dawn. Xerac claimed he had been confined there for centuries, but his account and the site's ultimate fate were not independently verified.

- **[[What Goes Up, Must Come Down]] (Session 70):** Discussed as the first of three urgent objectives in the queen’s briefing. The group recalls its history and reports concerning the undead.

- **[[Old Friends, New Allies]] (Session 79):** Queen Isabel reports undead throughout the Gilded Lands emerging from the Necropolis, including war and arena dead and animals. Imperial and Dwarven Forge forces help contain them; the party is instructed to prioritize [[Defeat the Necropolis]]. This is a report, not a visit.

- **[[Penny in the Air...]] (Session 81):** Phoebe and Leshy reach a dune overlooking the sunken Necropolis. A storm of sand and dust forms above it; party is still outside the city.

- **[[The Penny Drops]] (Session 82):** The adventurers reunite on a dune overlooking the Necropolis; neither the cause of the storm nor the state of the city interior is established.

- **[[Daniel's Last Session]] (Session 83):** Approaches through magical storm, encounters active Forbiddance and apparent planar boundary; Wasabi fights the Butcher.
- **[[Anyone and Everyone]] (Session 84):** Explores level 2, meets watchers, encounters cleaner cube and finds four tombs and Organ Storage/Collection.
- **[[The Scales Tip]] (Session 85):** Finds regenerative architecture, patrol, death crystals, trapped bridge, shrine and library; Qhira recognizes Herc'Kane’s magic.

- **[[Part of the Ship, Part of the Crew]] (Session 86):** Explores shrine and level-three settlement; uncovers pasture containment and fights Ol’ Betsy.
- **[[Dying for Pie]] (Session 87):** Qhira reaches forge; companions find Leshy in the coliseum.
- **[[Mother's Wrath]] (Session 88):** Frees Leshy and defeats the arena combatants; discovery of suspicious elixir bottle.

- **[[Krack a Lackin]] (Session 89):** Investigates regenerative material, activates the forge and sees the aquatic exhibit flood; reaches Level 4 stairs.
- **[[Experimental Gloryholes]] (Session 90):** Investigates corrupted faith shrines, disables disinfection security, defeats Experiment No. 3 and reaches sacred statue chamber.

- **[[Campaigns/Sands of Desolation/Session Journal/Lich, Please|Lich, Please]] (Session 91):** Bypasses the Eidolon shrine, opens advanced runic doors, investigates the chained experiment and forbidden library, defeats the false lich in the throne room, and studies its elemental crystals. These are local discoveries and victories, not proof the Necropolis is neutralized.

## Additional Details


> [!warning]- ✧ Out-of-Character Knowledge
> Keep player-only information separate from what the party knows.
> Link the original OOC source note here when applicable.

> [!warning]- Stage 2 — restricted supplemental evidence
> Wiley confirms the gladiatorial beasts' names **Blitzbone** and **Death Gazer Gore**. The priest's name/title and interval since the arena’s last use remain undetermined. The earlier spellings remain in original sources; no complete creature statblocks are known or added. [[Reconstruction/Sands of Desolation/Sources/DM & Player Clarifications/2026-12-14 Supplemental Text Clarifications - Owner Relay|December 14 owner-relayed clarifications]].

> [!warning]- December 15–16, 2026 — supplemental player knowledge
> Wiley emphasizes that the site has collected corpses of the kingdom’s dead (victors, losers and beasts) throughout its history, yet the expected major undead force is not visible to the party. The reason for its absence and Xerac’s lack of intervention are not disclosed. The apparent absence does not mean no undead remain or that the site is abandoned. Mason subsequently confirms the aquatic exhibit’s creature was an undead kraken and contributed something arcane to the forge in addition to the aquarium supplying water. No exact process, effect of losing the kraken or subsequent destination is established. [[Reconstruction/Sands of Desolation/Production Supplemental Updates/2026-12-15 - Production Supplemental Update|December 15 Production supplemental update]].
