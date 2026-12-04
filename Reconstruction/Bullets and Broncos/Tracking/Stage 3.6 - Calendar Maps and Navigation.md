# Stage 3.6 — Calendar, Maps and Navigation

Date: 2026-12-04. Static package prepared; live/plugin verification pending.

## Scope

- Eight map notes from existing, inspected map assets, using current v2 map template; exact image dimensions and unique Leaflet IDs. Pixel-only scale until calibration; local map setup adds a pixels option, without modifying shared templates or scripts. Manual marker mode; existing source-map symbols remain in the images. No new markers or inferred distances.
- Seven new foundational Place notes and updated Ithredell continent note, using v2 template. Source evidence: Austin’s Notes and Backstory (Gulch, Splinterwood, Rusty Spigot), Keera’s notes and backstory (Cliffspring, Dragonsclaw, Abernathy Manor), Charm’s notes (Cliffspring), Session 97 (Zaropia), existing named map assets, Andrew’s December 4 clarification. Cliffspring and Dragonsclaw are attached to the continent as a broad organizational parent, not a verified immediate region. Manor and Zaropia parent left unset. No current statuses inferred.
- Zaropia top map links to four existing floor images; other battle maps are retained for Stage 4.
- Current Calendar.md from Stage 3.2 already points to calendar `Bullets and Broncos` and world `Ithredell`. No replacement or plugin changes needed in this package. Existing date values untouched.
- Homepage already queries world maps and places dynamically; no homepage replacement, preserving user's banner-height: 650 and other local edits. Screenshot confirms banner, title, controls and homebrew link render.

## Import and live checks

1. Extract package at vault root after revised Stage 3.5.
2. Check homepage Maps and Places tables and open each interactive map. Verify image bounds, zoom, and navigation. Pixel distances are not real distances.
3. Confirm Calendar.md renders the intended calendar; verify existing in-game dates and calendar ID. Supply Calendarium and Leaflet data.json if configuration review is desired; redact unrelated personal data if needed.
4. Once world maps are confirmed, remove the obsolete campaign-local `Maps/Bullets and Broncos Map.md` only if it is still the original empty placeholder (frontmatter only) and has no needed inbound links. No automatic deletions.
5. Confirm Stage 3.4 placeholder cleanup and run final scoped checks in Stage 3.7.

No original sources, shared templates, scripts, assets, or plugin configuration modified. No Stage 4 reconstruction started.
