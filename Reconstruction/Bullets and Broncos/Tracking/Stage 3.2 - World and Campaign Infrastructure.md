# Stage 3.2 – World and Campaign Infrastructure

Date: 2026-12-04. Baseline: `Bnb Stage 3 Initial.zip` plus Stage 3.1 tracker. Related: [[Stage 3.1 - Initial Vault Audit]] · [[Reconstruction Ledger]] · [[Reconstruction Status Tracker]]

## Decision

Andrew confirmed: “Ithredell is the continent all my games take place on”. The player chose Ithredell as the vault world identifier and requested a separate continent note. This supersedes the provisional Andrew's World identifier. The planet name is unknown; no parent location or geographic boundaries are inferred. The continent note serves as the initial world overview.

## Changes

- Updated `world` metadata in all 23 rendered BnB campaign notes from Andrew's World to Ithredell; all other bytes in those notes are preserved. The local unrendered template uses the existing world lookup and was not edited.
- Created the standard `Worlds/Ithredell/People`, `Places`, `Organizations`, `Maps` folders and campaign `The Party` and `Mysteries` folders, matching `prepareNewCampaign.js`. Empty folders may not be retained by Git; create manually if missing after extraction.
- Created [[Worlds/Ithredell/Places/Ithredell|Ithredell]] using the current Place template; linked existing map asset without configuring a map note or assigning geographic relationships.
- Created campaign People, Mysteries, Session Journal and Character Reference viewers from current templates. Character Reference is intentionally unfilled pending character reconciliation. Session viewer uses the existing session journal metadata, not an independently verified chronology.
- Updated live ledger, roadmap and status tracker. The earlier inventory and Stage 3.1 audit remain historical baseline records.

## Deferred / import notes

Extract into vault root, overwrite matching files. No deletions or moves required. Existing legacy campaign-local folders and placeholders remain intact until 3.4; do not treat them as canon. Homepage stays legacy until 3.3 (the new journal viewer now exists at its existing link target). Old map stub and actual maps remain untouched except its world metadata; map configuration is deferred. Both genuine quests retain their original calendar fields and dates pending 3.6; no calendar settings are changed. No shared scripts, assets, templates, sources or unrelated campaigns are modified. If Stage 3.1 was not imported, import it first, then this package.

## Verification

- All 23 existing rendered campaign notes retain byte-identical content apart from the world metadata line.
- All 28 rendered campaign/world notes in scope parse as YAML (23 migrated + 4 reference notes + 1 continent note). The legacy unrendered session template is unchanged.
- All new template placeholders are resolved; no new runtime code is introduced. New direct note and asset links have existing or packaged targets. No entity relationships are asserted beyond the confirmed campaign association.
- Actual Dataview, Meta Bind, QuickAdd and Calendarium behavior requires live Obsidian verification. Legacy image ambiguity, quest numbering, dates and character identities remain deferred.

Next: Stage 3.3 – Campaign visual identity and homepage.
