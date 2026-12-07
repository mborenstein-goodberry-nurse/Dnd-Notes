# Batch 13 — Scoped Final Static Audit

**Basis:** Batch 13 Initial.zip plus player-reviewed journal, dashboard, Party card, Handbook, retroactive Party, worldbuilding pass, refinements and metadata review overlays in application order. Meridian removed in the simulated overlay as instructed; historical aliases retained. This is not a fresh export of the user’s live vault.

## Results

- 71 scoped Markdown files; 64 frontmatter blocks; 1276 explicit link occurrences; 0 unresolved; 0 journal links without aliases; 0 YAML errors.
- Existing five-card dashboard validator passed Sessions 43–46 (grid/callout depths, collapsed scene overview, footer, table alias escapes). Party blocks were not modified by supplemental corrections. Session 46 Conditions contains distinct Arthur death, shared-body injury/unconsciousness, and assembled leaders’ deaths.
- Targeted reciprocal relationship checks passed for seven person pairs: Diane–Joseph, Diane–Auriel, Auriel–Joseph, Damien–Graves, Damien–Soren, Arthur–Soren, Arthur–Damien. Two house pairs passed: Greymont–Waveland and Greymont–Veldrama. These checks do not claim a comprehensive audit of every relationship in the entire vault.
- Confirmed resolved parentage mystery; active quest and roster; no level increase before Batch 14. New laboratory and corrected fiefdom use supported `Other` location type (no dedicated Laboratory or Fiefdom dropdown). Unknown metadata retained where sources do not establish details. Gavin’s council role documented in summary/description rather than creating an unsupported organization or placing a Place link in organization affiliation metadata.
- Link check counted explicit path occurrences in scoped content; YAML-escaped apostrophes normalized. Historical reconstruction documentation is excluded from explicit path counts; legacy short links, live Dataview queries, live template rendering and Git status are not verified. Audit includes previous worldbuilding overlay files as well as the supplemental changes.
- Original journals and preserved legacy duplicate are not deleted. No full-vault rewrite performed.

## Local checks remaining

Confirm actual import and Meridian rename, render affected notes, verify relationship/organization views and Session 46 dashboard, and commit/synchronize. Deferred questions are not blockers. Final campaign-wide QA remains a separate post-reconstruction phase.

## Independent actual-export verification — December 6, 2026

**Basis:** `Batch 13 Final.zip` supplied by the owner, compared with `Batch 13 Initial.zip` and the 13 successive reviewed patch archives (latest version of each path wins).

- Archive: 2,655 entries; CRC integrity test passed. All 36 supplemental integration files match byte-for-byte. Of 125 distinct paths in the applied overlays, 124 match exactly and the sole absent path is `Worlds/Astodan/Places/Meridian.md`, as intended. `Helm.md` is present; no stale Meridian wikilinks found in Sands campaign or Astodan world notes.
- Compared with the initial snapshot: 124 changed/new Markdown files (31 new, 93 existing updated), one removed Markdown file (Meridian). All 103 changed-file YAML frontmatter blocks parse. 3,117 explicit link occurrences checked in changed Sands campaign and Astodan world Markdown; zero unresolved targets and zero missing aliases on explicit journal links. 113 populated inline-select metadata values checked against their locally declared options; no invalid values found.
- 49 unique numeric reviewed checkpoints through Session 46 (0, 2.5, 15.5 included); no duplicates. Sessions 39–46 pass the original five-card validator. Nine targeted reciprocal relationship pairs independently rechecked (seven person and two organization pairs). The resolved parentage, shared-body Active roster, individual Arthur death, treaty and deferred evidence remain in the final export.
- The Party card patches match the exported files. Session 14's verbose contextual entries and older combined Gains/Conditions layouts are retained as previously agreed; no retrospective narrative rewrite is attempted here.
- The roadmap and status tracker are updated to reflect actual export verification, Batch 14 readiness, Session 41's evidence gap, and provisional catch-up/consolidation planning. Latest session label 93 is not independently normalized against the projected canonical target 86; the post-archive count is provisional.

**Remaining:** live Obsidian rendering and local Git status/commit/synchronization, evidence gaps, and campaign-wide post-reconstruction audit. No new campaign content changes required by this export check.
