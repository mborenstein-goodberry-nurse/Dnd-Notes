# Stage 3.1 – Initial Vault Audit

Baseline: `Bnb Stage 3 Initial.zip`, 2026-12-04. Static inspection only. Related: [[Reconstruction Roadmap]] · [[Reconstruction Status Tracker]] · [[Reconstruction Ledger]]

## Stage 2 handoff

All five tracking Markdown notes are present, including the worldbuilding-first Stage 4 roadmap and seven provisional batches. Stage 2 tracking import is verified in this snapshot. No historical reconstruction has begun.

## Baseline and findings

- 2,639 archive entries; 24 Markdown files in the BnB campaign folder, matching the source inventory.
- Campaign and all rendered BnB content notes already use the provisional world `Andrew's World`. No corresponding world folder exists.
- 23 rendered campaign notes have parseable YAML frontmatter; the remaining file is the unrendered `New Session.md` Templater template.
- Existing campaign dashboard is legacy: `Da Party`, campaign-local People/Places/Maps, generic RPG banner, obsolete New Incident control, missing journal viewer target. Current v2 template uses `The Party` and world-scoped People/Places/Organizations/Maps, and campaign-scoped viewer notes.
- Four party placeholders, one NPC placeholder, one location placeholder and one significant-item placeholder. Review before removal; do not promote placeholders into canon.
- Calendar note already targets `Bullets and Broncos`. Actual Calendarium settings are absent from the supplied snapshot; preserve existing calendar and verify in Obsidian.
- Quest Board has two substantive quests, `Learn Blacksmith's Tools` (#1) and `Upgrade Ankheg` (#0), plus legacy setup quest (#0). Setup should retain reserved #0; propose renumbering Upgrade Ankheg to #2, not changing its status. Both substantive quests use world-name calendar reference and zero-valued dates; no actual dates should be invented.
- Eight historical journals (88–92, 95–97); only 97 uses current dashboard. Session 0 is setup material, not a verified played session. Local `New Session.md` is an older template, despite current shared v2 template being present. Preserve raw logs, numbering, titles, and existing supported dates; do not infer missing game dates or events. Six historical journals (88–92 and 95) plus setup note have zero dates; 96 and 97 have recorded in-game dates. Do not change recorded date mappings before calendar verification.
- 32 files in `z_Assets/Bullets and Broncos/`, including many named maps. Existing map note is empty. Review geography and map scale before creating definitive map relationships.
- Image links: Session 89 and 97 both use bare `image.png`, with two matching files in snapshot; Session 97's `image-1.png` through `image-4.png` each have multiple candidates. Session 90's `image-7.png` matches a BnB asset; Session 91's `image-8.png` matches only an asset under Bestiary, so its intended target needs verification. Do not silently relink ambiguous images.
- Source Inventory identifies Six-Shooter and tavern/property references; detailed rules extraction deferred. Use only mechanics evidenced in play or confirmed by DM, not entire reference modules as campaign canon.

## Proposed modernization sequence

1. Establish `Worlds/Andrew's World/` and v2 campaign folder/viewer infrastructure, including a lightweight world overview as agreed in the roadmap. Use current metadata-driven templates and scripts, not a new campaign creation macro on an existing campaign. No shared framework changes assumed.
2. Modernize dashboard and visual identity; choose banner in collaboration with user.
3. Replace/remove verified empty placeholders, seed supported character records and Character Reference, update Quest Board/setup quest, modernize journal layouts while preserving source material. Defer substantive historical expansion to Stage 4.
4. Review established homebrew, source links, map and image assets and calendar metadata; preserve originals and document uncertainty.
5. Static integrity audit (YAML, relevant links, relationship reciprocity, source preservation) followed by live Obsidian smoke test with user.

## Constraints

No campaign content, source files, scripts, assets or plugin settings were modified by this audit. Proposed folder/world overview and quest-number changes are not applied. Static file inspection cannot verify plugin runtime behavior, calendar configuration, exact ambiguous image targets, or session attendance.
