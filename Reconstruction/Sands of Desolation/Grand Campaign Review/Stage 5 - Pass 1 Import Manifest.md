# Stage 5 — Pass 1 Import Manifest

## Import instructions

1. Extract this archive into the root of the local SOD-Migration vault, preserving paths. It is a narrow documentation-only overlay against the Stage 5 Initial snapshot after Stage 4 Pass 7.
2. Allow the two existing review documents to be replaced if they match the baseline hashes below. Their original contents are preserved verbatim with an appended Stage 5 section. If locally edited since this baseline, reconcile rather than overwrite blindly.
3. Open [[Stage 5 - Pass 1 Review]] and follow its Live Review checklist. Verify the local Git checkpoint after the review. No manual deletion is required.
4. Await completion of owner Live Review before Pass 2.

## Exact overlay inventory

Four content entries plus this manifest, all under the excluded Reconstruction review folder. No gameplay notes or templates, source files, renames or deletions.

| Action | Relative path | Baseline SHA-256 | Overlay SHA-256 |
| --- | --- | --- | --- |
| Replace (append only) | `Reconstruction/Sands of Desolation/Grand Campaign Review/Master Review Register.md` | `942aa06a9b171ab18d77900433c52563a8cb86495e143132d3a53a707c0696cc` | `628f932d8abc7909e2f4db4d2727c857c0dd21bf4203aedc9760769885d323f1` |
| Add | `Reconstruction/Sands of Desolation/Grand Campaign Review/Mechanical Continuity Register.md` | — | `50d4ae7cc73100e10346fa9ff945cae6111ad6e4ae47ad8fe669dfbffc5a7ae1` |
| Replace (append only) | `Reconstruction/Sands of Desolation/Grand Campaign Review/Review Standards and Scope.md` | `b6a80c5f5db25ad9d3a3f36df039bf08b49a1ee820dfb18e11377b4316ac8985` | `8246089335b15fdceb182681e70aa35cfb64086f66d9b0837242b4cea2c224c5` |
| Add | `Reconstruction/Sands of Desolation/Grand Campaign Review/Stage 5 - Pass 1 Review.md` | — | `c8f207cbb7180136e01470c22c1a467e9261be57d6299aa81bc298bd2e69665a` |
| Add | `Reconstruction/Sands of Desolation/Grand Campaign Review/Stage 5 - Pass 1 Import Manifest.md` | — | Self-reference omitted |


## Static QA

- Exactly 5 Markdown files: 3 new review records (register, review, manifest) and 2 append-only replacements (standards/master register). No unrelated paths or deletions.
- 103 unique stable MC IDs and unique source paths: 91 core plus 12 supplemental. All 103 source paths exist in the supplied Stage 5 Initial snapshot, and all are queued for substantive review. Pass assignments reconcile to register totals. Eight Other context notes and party dashboard separately listed.
- All register target paths and new document references exist in the baseline or overlay, including path disambiguation for campaign items that have same-name generic rule notes. The baseline ID column is archival; a dash means no Stage 1 row matched that path.
- Checked metadata counts against original item frontmatter. No item frontmatter, template or other gameplay data is changed. All previous bytes in the existing review documents are preserved exactly.
- Owner-side Obsidian rendering, import and Git checkpoint remain pending. Stage 5 content passes and later full-vault technical checks have not been performed by this overlay.
