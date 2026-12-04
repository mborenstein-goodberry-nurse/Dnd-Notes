# Stage 3.3 – Campaign Visual Identity and Homepage

Date: 2026-12-04. Baseline: `Bnb Stage 3 Initial.zip` plus Stage 3.1 and 3.2 packages. Related: [[Stage 3.2 - World and Campaign Infrastructure]] · [[Reconstruction Status Tracker]]

## Changes

- Replaced the legacy campaign homepage with a rendered version of the current shared Campaign template. Retained existing campaign metadata (date, world, campaign, status, role, system) except the banner path. All template DataviewJS blocks are preserved verbatim apart from line ending normalization; no shared template or script edits.
- Added the advertised campaign subtitle and direct link to the confirmed [[Worlds/Ithredell/Places/Ithredell|Ithredell]] continent note.
- Added `[[z_Assets/Bullets and Broncos/Bullets and Broncos.png]]`, original AI-generated campaign artwork in a wide pencil-and-ink Western fantasy style, and set the campaign banner to that asset. The artwork is atmospheric, not canonical geography or evidence of specific structures, events or magical phenomena. No custom banner placement overrides were applied; use existing defaults and adjust in Obsidian if desired.
- The homepage now uses the standard v2 controls, priority-sorted quest tables, mysteries, recent sessions, Character Reference, party, recent NPCs, organizations, maps and hierarchical places. The world sections read Ithredell, not the old campaign-local folders. The old campaign-local placeholders remain preserved and are excluded from the new views until Stage 3.4 reconciliation.

## Verification

- YAML parsed; all original frontmatter values except banner preserved.
- 9 DataviewJS blocks passed Node syntax checks; direct homepage note links (6) resolve against the baseline and Stage 3.2 package. All template placeholders rendered. PNG verified readable.
- Existing active Setup Quest still has priority 0 and will appear as main quest under the standard template; real quest numbering and status are deferred. Existing map stub does not appear in the new world map view until migrated. Empty party/NPC/organization sections are expected until supported records are added; no placeholder is treated as canon.
- Live plugin rendering, QuickAdd button execution, banner crop/placement and inherited banner behavior are not verified here. Current default banner behavior is retained for notes without explicit overrides.

## Import

Extract into vault root after Stage 3.1 and 3.2; overwrite matching files. No deletions required. If the homepage was locally edited after the Stage 3 snapshot or Stage 3.2 import, merge rather than overwrite. No source material, journals, quests, other campaigns, scripts, or shared templates changed. Next: Stage 3.4 – Note modernization and metadata.
