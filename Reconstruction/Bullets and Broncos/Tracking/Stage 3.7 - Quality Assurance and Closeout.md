# Stage 3.7 — Quality Assurance and Closeout

Date: 2026-12-04. Scope: imported Bnb 3.6 Snapshot.zip, original Stage 3 baseline, supplied Calendarium and Leaflet configurations, and user screenshots. Static closeout ready for import; remaining live smoke tests and historical questions are deferred explicitly. No Stage 4 extraction performed.

## Verification

| Check | Result |
|---|---|
| Input archives | All three CRC integrity checks passed |
| Campaign/world Markdown | 51 notes (includes obsolete map placeholder and five plain Markdown homebrew notes) |
| YAML frontmatter | 46/46 parsed; 14 explicit path wikilinks in parsed frontmatter resolve |
| DataviewJS fenced blocks | 126/126 syntax checked with Node; not executed in Obsidian |
| Geographic parent relationships | Eight Place notes, all assigned parents resolve; no cycles; provisional parent assignments preserved |
| YAML relations | 0 entries in scope; no reciprocal pairs to validate yet |
| Maps | 8/8 image dimensions, bounds and unique IDs verified; screenshot sample renders; homepage lists 8 maps and 8 places |
| Legacy cleanup | 8/8 removed and archived; archive content matches original after world migration and newline normalization |
| Original reconstruction sources | 16/16 unchanged from initial snapshot |
| Shared Guide, templates, scripts and unrelated content | No changes or additions outside intended BnB/Ithredell scope |
| User customization | Homepage banner-height 650 preserved; homepage excluded from closeout package |
| Campaign-local homebrew | Five module notes plus central campaign reference; no third-party rules added to shared Guide |

## Calendar and map configuration

Calendarium 2.1.0: registered BnB calendar ID `ID_992b3bd93958`. Saved current 17 Eleasis, 1895 (internal month index 10, note month 11); Session 96 is 16 Eleasis and Session 97 is 17 Eleasis. These match the current session template's one-based `fc-date.month` conversion. Other dates remain unset when unknown; Session 0 is a setup note, not a played-session date. Harptos/Faerûn base calendar includes imported seasonal and festival entries; their Ithredell canonicity, the 1940 DR versus 1895 discrepancy and tenday conventions remain unresolved (Ledger Q02/Q03). Global automatic parsing is disabled; do not change shared settings based on this audit. Actual calendar rendering and session creation require user-side smoke testing. No plugin settings changed.

Leaflet 6.0.5: no saved marker set matches the eight new map IDs. Two unrelated marker sets exist and are untouched. Maps use original images and pixel-only scales; no inferred distances or new markers. User screenshots confirm three sample maps render and homepage tables populate; other maps are statically validated, not individually live-tested. Defer default zoom, calibration, marker placement, nested navigation and Zaropia floor navigation; keep provisional location classifications and parents until supported.

## Closeout corrections

- Correct obsolete Initiative path in Sessions 88, 89 and 91 (five link occurrences). Qualify Catoblepas and The Lonely links in Session 88 to the existing standard bestiary notes. No narrative or dates rewritten.
- Complete administrative Setup Quest for the already-running campaign, leaving unchecked historical/character/live tasks visible with a deferral explanation; do not claim the original setup tasks all occurred. Correct its local homebrew guidance to match the user decision. Existing personal quest statuses remain unchanged. The homepage chooses the highest-priority active quest dynamically; no new main story quest inferred.
- Manual deletion after import: `Campaigns/Bullets and Broncos/Maps/Bullets and Broncos Map.md`. Verified frontmatter-only, no actual inbound wikilinks in snapshot. Delete only if unchanged locally. Remove empty folder if desired. Do not remove world maps.

## Deferred historical issues and live follow-up

- Unresolved Bandersnatch and Raggedy Anne links need entity reconciliation; Saving Throws has no exact note; do not create unverified rule/creature notes. Session 89 and 97 generic image filenames are ambiguous; Session 91 image-8 currently resolves outside BnB assets and requires source confirmation. Preserve these original links pending Stage 4. Map code comments naming the maps are not active embeds. No blanket rewrite of historical journal links.
- Session 0 synopsis, complete Austin character reference (including name/rename, features, current class and level), party statuses/relationships, actual game dates and source numbering are Stage 4/5 work. Current starter notes are not complete character sheets. Keep canon, historical knowledge and OOC evidence distinct.
- User-side smoke test: open Calendar note, verify date and calendar selection, test journal creation on a disposable note (remove test note afterward), check remaining map views and homebrew link, confirm setup quest no longer appears in active list. No need to delay source review for these nonblocking checks.
- Future visual refinements: possible Splinterwood/Rusty Spigot banner after reconstruction. Keep existing 650 height. No global architecture changes.

## Handoff

Stage 3 modernization is complete at the static/package level, subject to importing this closeout and deleting the obsolete placeholder. Remaining live checks are explicit, not assumed passed. Begin Stage 4 Batch 1: source slots 1–24 plus unassigned early entries, with Austin's backstory and notes, correspondence and Rusty Spigot business records. Prioritize worldbuilding; build concise evidence-supported journals only where session identity is established. Preserve significant undated history outside fabricated session numbers. No source evidence or rules PDFs modified.
