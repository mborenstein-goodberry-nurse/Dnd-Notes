# Stage 3.5 — Campaign Homebrew Integration

Date: 2026-12-04 · Revised package prepared; live import pending. Supersedes the unimported original Stage 3.5 package.

## Scope and decisions

- Reviewed the seven retained rules PDFs (text extraction), the three player-note ZIP exports, Austin's Markdown notes, existing journal logs and quests, and Chapter 9 of the Archivist's Handbook. Visually checked the PDF pages for Luck, mount training and establishment checks. The blank Six-Shooter sheet is not an actual character sheet. No external sources required.
- Added five clearly named optional published-variant notes under `Campaigns/Bullets and Broncos/Other/Homebrew/`. Per user direction, third-party modules and campaign house rules are both campaign-local homebrew; the shared Wanderer’s Guide is unchanged. No new metadata schema, shared templates or plugin changes. Published mechanics are distinct from actual table rulings.
- Added [[Campaigns/Bullets and Broncos/Other/Bullets and Broncos Homebrew]] with observed mechanics, links, and explicit uncertainties; linked it from campaign home and Character Reference. Changes to both navigation notes are limited to one link insertion each, based on the preceding packages.
- No worldbuilding notes created, no historical journals rewritten, no original sources altered, no files to delete. Stage 3.6 handles maps and foundational locations. Stage 4 handles character-specific abilities, named equipment, properties and encounter mechanics.

## Evidence ledger / remaining clarification

| Topic | Source | Next action |
|---|---|---|
| Luck | Keera and Valerie notes, opening sections; Six-Shooter II p. 5 | Confirm adopted check procedure and score changes |
| Starsigns | Keera opening section; Six-Shooter III pp. 7–8 | Confirm actual sign benefits and calendar mapping |
| Ride Like the Wind | Keera notes, explicit downtime plan; Six-Shooter III p. 10 | Confirm completion and Wildfire's benefits |
| Sanity | Keera, Valerie, Charm opening sections and later entries | Obtain Andrew's full procedure, not just character values |
| Intoxication | Keera and Valerie notes | Obtain threshold and consequence rules |
| Equipment | Keera reminders and later acquisition notes; Valerie inventory | Confirm scope of Critical Point, tower shield and firearm rules; defer other equipment |
| Business | Austin Rusty Spigot section; Valerie Sleeping Bat export; Durnan p. 3, Alyth p. 32 | Confirm whether the two published systems are both used, modified, or alternatives |
| Hunting/foraging | Session 97 | Request correctly identified GroupMe screenshots or original text; ambiguous embeds not relinked |
| Local rulings | Sessions 88–89 | Preserve context; avoid universalizing |
| Character-specific and encounter mechanics | Valerie, Keera, Wildfire and journal logs | Stage 4 reconciliation |

## Import and QA

- Import this revised package instead of the original Stage 3.5 package, after Stage 3.4, overwriting only unchanged matching files. No deletions are required because the original package was not imported. If you edited either navigation note locally, insert the single Campaign Homebrew link manually instead.
- Static checks: ZIP integrity, YAML parsing for notes with frontmatter, exact targets of new explicit wikilinks, five unique campaign-local rules filenames, no modifications to source files or shared core rules. Live Obsidian rendering and PDF link behavior remain untested.
- No .obsidian files required. Stage 3.6 may require specific plugin configuration for calendar/map verification.
