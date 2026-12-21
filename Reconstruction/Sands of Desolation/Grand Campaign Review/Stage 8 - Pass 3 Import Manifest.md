# Stage 8 — Pass 3 Import Manifest

Extract at the root of **SOD-Migration**, after the owner-confirmed Pass 2 overlay import/commit. Baseline = Migration Stage 8 Initial + Stage 8 Passes 1 and 2 overlays. Do not import in Production. Verify baseline hashes before replacement; preserve divergent local edits. Documentation only, no deletion, rename, source/asset transfer or Git operation.

| Prior overlay | SHA-256 |
| --- | --- |
| Grand_Review_Stage_8_Pass_1_Overlay.zip | 2c4926b142d00c3f416d77b2541db4447e53a93bfa7c63b8fa54bd855d47bd8f |
| Grand_Review_Stage_8_Pass_2_Overlay.zip | 35e0fa5ac7aaac9b11695edf77c0a8ad030f1ef3b7e9448f63269db67771d042 |

## Exact inventory

Eleven Markdown files (nine existing review/reconstruction/progress documents updated; two new review/manifest notes). This manifest is the eleventh file and self-excluded from the hash inventory. No primary campaign/world records, shared Handbook, templates or other-campaign records modified.

| Action | Relative path | Baseline SHA-256 | Overlay SHA-256 |
| --- | --- | --- | --- |
| Replace | `Grand Campaign Review - Progress Report.md` | fb398f17ca003ec643852d4e26f6d18544164d0557809ce593b1e89363c00466 | c0ce998eb5f097003d1206c42f33399ce22e83076be60196f5b0532262fb0a4f |
| Replace | `Reconstruction/Sands of Desolation/Deferred Evidence Ledger.md` | 3b0de04571ad434943060c5aa3f7b6c9153be694e2fc55b5bf9cbc60aa94fb24 | 7f3891316beaf7512dbc5545887c82fc4ae7f4dd29709a190d8e28c4ce8a84ea |
| Replace | `Reconstruction/Sands of Desolation/Grand Campaign Review/Live Session Integration - Roadmap Addendum.md` | 8c68dee02ea98da32c3c21daacf53e08a1a54c57e42a831f039f075f72682df3 | 3708e8c6826eb1c4dcaa5c690c85e7fd9bb6f14af1e19e6043f080b6787c07d9 |
| Replace | `Reconstruction/Sands of Desolation/Grand Campaign Review/Master Review Register.md` | 3426f0919414bb27e8bd6f7a463f959c62acc23de0f7bde2d466cc48ded37a82 | b49e8a478ecde49c087480775e0cc2b4d3c1bbb0b71e9d882ff2fb7f7f64d8e3 |
| Replace | `Reconstruction/Sands of Desolation/Grand Campaign Review/Review Standards and Scope.md` | e8fbdfb13dc735f4d82754ebd832032269aadab9c0cc918ec1d915ae897eafe4 | febf6e7714d379c1c909e3e2ef1cc51ee0bd94b4231d6dec69da47ea46bdfd16 |
| Replace | `Reconstruction/Sands of Desolation/Grand Campaign Review/Stage 8 - Pass 2 Review.md` | 4e49b0b6eb78f830200ef9c60802b2ea31f301da729a722d308ed333dd002bd6 | 9b2ae1b79cb7f15a46dacd80ed983797163f35a7ae7482595d5900c119cc230b |
| Create | `Reconstruction/Sands of Desolation/Grand Campaign Review/Stage 8 - Pass 3 Review.md` | New | d4c0a961ff91496567baa98820a654310b0ce9f2c600c691e4a00f714f78cd6e |
| Replace | `Reconstruction/Sands of Desolation/Grand Campaign Review/Supplemental and Deferred Evidence Disposition Register.md` | dee276e8906fbc1a04893c9f828482301f2faad6f90cf6802498760eda095fe8 | a81eaae8199fef2d63b97c0325bfc62a15d1e3e30eb367b694178dfa9bb92b96 |
| Replace | `Reconstruction/Sands of Desolation/Phase 3/SOD_Phase3_Reconstruction_Status.md` | 9933272254fdf49cf4ab341d61667e80c1643c7e820cea0df9115c22c697fdec | f25794254a34b6e327bb4b65d74e0907e831ac5b384c6103b4301991c8308918 |
| Replace | `Reconstruction/Sands of Desolation/SOD_Phase3_Remaining_Migration_Roadmap.md` | 3f04f83ae9611c77f961c897e521d08f57dbf017310ec54ced19979c9f73d765 | 505a10618aa68ec8b0e37ad99c5ff5b853cd4c4d2c1233978057ae4049207939 |

## Validation

- Exact overlay path allowlist, ZIP integrity, per-member baseline and overlay hashes verified. Both original branch inputs and prior accepted overlays unmodified.
- Ledger archive notice inserted immediately after original heading; deleting just that notice and newly appended closeout reproduces the exact previous ledger bytes. Original historical clocks, original evidence and all 44 counted answers retained.
- Final disposition register preserves all 37 Pass 2 D001–D037 crosswalk rows byte-equivalent by line and the three added retrospective answer rows (42–44); no reclassification or tally increment.
- All append-only notes retain prior bytes before new dated checkpoint text. Progress report frontmatter unchanged, current accepted stage count 7/10 pending final owner Live Review, projected 8/10. Shared Handbook remains unchanged; no primary data, links/metadata or Production changes.
- New note references resolve against combined Migration base + Pass 1/2/3 overlay files. Production source/commit inventory remains a handoff, not asserted integration or branch parity. No Obsidian rendering or Git operation independently verified.

Suggested commit: `SOD: Retire historical deferred evidence and close Stage 8`.
