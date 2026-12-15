# Baseline Technical Findings

> [!warning] Restricted review workspace
> Contains audit references and potentially private player/DM evidence. Keep under the excluded Reconstruction folder; do not export to players.

Static candidates, not approved edits. Obsidian runtime and exact link resolution are not available here. Do not mass-fix based on these heuristics.

- ZIP CRC verification passed; no duplicate file paths.
- Archive manifest SHA-256 match: True; inner archived ZIP CRC passed: True.
- Scoped Markdown frontmatter parse errors: 0. Vault-wide parse errors: 7 (see below).
- Canonical session numbers unique and consecutive 0–90; six fractional records.
- Missing standalone Batch 03 record is already documented in Batch 22 consolidation; no newly inferred loss.
- Two untyped campaign notes: Arch Demon Notes (frontmatter has no type), Supplemental Character Biographies - Standards (no frontmatter; intentional local reference possible). Preserve until review.
- No source file, journal, entity, quest, mystery, template or system file modified.

## Frontmatter parse exceptions (whole vault)

| Path | Parser result |
| --- | --- |
| `z_Templates/1. Story World Templates/Creatures/Party Member.md` | while constructing a mapping |
| `z_Templates/1. Story World Templates/Events/Mystery.md` | while parsing a flow mapping |
| `z_Templates/1. Story World Templates/Events/Quest.md` | mapping values are not allowed here |
| `z_Templates/1. Story World Templates/Notes/Campaign.md` | while constructing a mapping |
| `z_Templates/1. Story World Templates/Notes/Character Reference.md` | while scanning for the next token |
| `z_Templates/1. Story World Templates/Notes/Session 0 Journal.md` | mapping values are not allowed here |
| `z_Templates/1. Story World Templates/Notes/Session Journal.md` | mapping values are not allowed here |

## Link candidates in campaign/world records

File targets only; anchors not checked. Fenced code skipped. Case-insensitive basename fallback is approximate. Archived source candidates require provenance-aware redirects, not deletion.

| Class | Target | Occurrences | Source record IDs |
| --- | --- | --- | --- |
| Ambiguous basename | `Bag of Beans` | 1 | R214 |
| Ambiguous basename | `Deck of Many Things` | 2 | R285, R504 |
| Ambiguous basename | `History` | 6 | R104, R201, R216, R239, R244, R266 |
| Ambiguous basename | `Light` | 1 | R285 |
| Ambiguous basename | `Shield` | 2 | R206, R318 |
| Unresolved target candidate | `All''s Well That Ends Well` | 6 | R352, R407, R423, R424, R447, R505 |
| Unresolved target candidate | `Anvil''s Flame` | 3 | R037, R069, R331 |
| Unresolved target candidate | `Arthur''s Family Farm` | 6 | R054, R071, R166, R423, R424 |
| Unresolved target candidate | `Battle for Weary''s Keep` | 2 | R349, R440 |
| Unresolved target candidate | `Campaigns/Sands of Desolation/Session Journal/All''s Well That Ends Well` | 3 | R071, R166 |
| Unresolved target candidate | `Campaigns/Sands of Desolation/Session Journal/Touching Kona''s Wood` | 7 | R330, R344, R359, R392, R398, R483, R503 |
| Unresolved target candidate | `Collin Moore''s Allegiance` | 1 | R174 |
| Unresolved target candidate | `Diamonds are a Girl''s Best Friend` | 16 | R026, R056, R076, R082, R171, R419, R443, R444, R456, R458, R459, R476, R508 |
| Unresolved target candidate | `Ember''s Rest` | 16 | R032, R046, R048, R060, R079, R161, R165, R170, R181, R186, R317, R355, R418, R426 |
| Unresolved target candidate | `Falatir''s Sacrifice` | 4 | R006, R066, R069 |
| Unresolved target candidate | `Falatir''s Search` | 1 | R178 |
| Unresolved target candidate | `Freddy Jr.` | 4 | R240, R372, R387 |
| Unresolved target candidate | `Gaia''s Cradle` | 7 | R008, R160, R177, R345, R376, R408, R429 |
| Unresolved target candidate | `Herc''Kane` | 1 | R013 |
| Unresolved target candidate | `Herc''Kane''s Magic in the Necropolis` | 1 | R159 |
| Unresolved target candidate | `Isabel''s Castle` | 10 | R015, R022, R160, R180, R187, R188, R295, R337, R348, R412 |
| Unresolved target candidate | `Jimminey''s Infernal Contract` | 1 | R187 |
| Unresolved target candidate | `Leshy''s Affliction` | 1 | R159 |
| Unresolved target candidate | `On Death''s Door` | 1 | R163 |
| Unresolved target candidate | `Queen Isabel''s Transformation` | 4 | R160, R180, R187, R188 |
| Unresolved target candidate | `The Corruption of Weary''s Keep` | 2 | R172, R174 |
| Unresolved target candidate | `The Disappearance of Weary''s Family` | 2 | R164, R174 |
| Unresolved target candidate | `The Fox''s Rise to Power` | 3 | R161, R170, R186 |
| Unresolved target candidate | `The Raven Queen''s Imprisonment` | 2 | R167, R170 |
| Unresolved target candidate | `The Rejuvenation Engine''s Potential` | 2 | R160, R175 |
| Unresolved target candidate | `The Wanderer''s Guide to the Multiverse/Classes/Barbarian/Barbarian` | 1 | R306 |
| Unresolved target candidate | `The Wanderer''s Guide to the Multiverse/Classes/Barbarian/Path of the Totem Warrior` | 1 | R306 |
| Unresolved target candidate | `The Wanderer''s Guide to the Multiverse/Classes/Bard/Bard` | 1 | R302 |
| Unresolved target candidate | `The Wanderer''s Guide to the Multiverse/Classes/Bard/College of Glamour` | 1 | R302 |
| Unresolved target candidate | `The Wanderer''s Guide to the Multiverse/Classes/Cleric/Cleric` | 1 | R302 |
| Unresolved target candidate | `The Wanderer''s Guide to the Multiverse/Classes/Cleric/Order Domain` | 1 | R302 |
| Unresolved target candidate | `The Wanderer''s Guide to the Multiverse/Classes/Druid/Druid` | 1 | R306 |
| Unresolved target candidate | `The Wanderer''s Guide to the Multiverse/Races/Kobold` | 2 | R301, R302 |
| Unresolved target candidate | `Waffles'' Affliction` | 1 | R179 |
| Unresolved target candidate | `Weary''s Keep` | 10 | R002, R023, R026, R030, R046, R164, R172, R174, R349, R440 |
| Unresolved target candidate | `Where Is Thornwick''s Son` | 1 | R181 |
| Unresolved target candidate | `Worlds/Astodan/Places/Gaia''s Cradle` | 2 | R010, R052 |
| Unresolved target candidate | `Worlds/Astodan/Places/Gilbert''s Guild Gate` | 2 | R370, R494 |
| Unresolved target candidate | `Worlds/Astodan/Places/Yomen''s Rest` | 2 | R005, R437 |
| Unresolved target candidate | `Wynn''s Curse and Exile` | 1 | R165 |
| Unresolved target candidate | `Xerac''s Iterations` | 1 | R159 |
| Unresolved target candidate | `Xerac''s Shifting Scales` | 1 | R159 |
| Unresolved target candidate | `Zorth''s Emporium` | 4 | R056, R076, R082, R444 |

## Percent-encoded asset/link candidates

| Record | Line | Excerpt |
| --- | --- | --- |

No matching candidate lines in the scoped campaign/world notes.
