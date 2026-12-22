# Stage 7 — Pass 5 Import Manifest

Extract into root of **SOD-Migration** after Pass 4 overlay and accepted local checkpoint. Baseline: Stage 7 Initial plus approved Passes 1–4 overlays. Compare baseline hashes before overwrite; preserve divergent local changes. No move, rename or deletion. Do not import to Production.

## Exact inventory

27 Markdown files: 20 revised mystery notes, five existing review/progress records, two new review/manifest records. 2 reviewed mysteries byte-unchanged; all other 58 mystery notes byte-unchanged.

| Action | Relative path | Baseline SHA-256 | Overlay SHA-256 |
| --- | --- | --- | --- |
| Replace | `Campaigns/Sands of Desolation/Mysteries/Jodie at the Northern Spire.md` | aab4acda00da4b7033934f9661b20947b90be392be9ff09e31be049fe0e00b15 | 095f72a837f01d7efe20d31aa8c570e142951371aa8f76bb8bc76215ebd2a822 |
| Replace | `Campaigns/Sands of Desolation/Mysteries/Karnet and Skeletor's Identity.md` | db63aa78d7ba3ebc5f7f2db533b771f9b7c5d7ee092caf3e36b203be8bbf28d7 | 37106cb9dc0e85c625fccbde61af97f0932e9e4303de443bf580715b09bf9ac1 |
| Replace | `Campaigns/Sands of Desolation/Mysteries/Leshy's Affliction.md` | 736d92aa17cbd9ca4f9ce90266b68f3cc55f3b4a7e603e19cb130740be8a0580 | a42e2fe1d2eab3f42977fd647ac065441b7aa9a8c093892a22518bf4007dc708 |
| Replace | `Campaigns/Sands of Desolation/Mysteries/The Emptying Necropolis.md` | 50ae8ce55b611ec7397928e98d15eb87fd7c440c54491afacea1786aa31ab26f | 350dc38cf93f3020853f5190624ff1a3e4ebf57955fe6df1cebedd9757a3a471 |
| Replace | `Campaigns/Sands of Desolation/Mysteries/The Fox's Rise to Power.md` | 04092553405bbe0c81d3a49e0759825ab1ee8f3bb43b0fb6c9dabac9683f864f | c9055b8dc9e58ea4df59065cbb6749425a03e83b48a32e0618312186fb083fd0 |
| Replace | `Campaigns/Sands of Desolation/Mysteries/The Fox's Token.md` | 6ea4454c560c63b53938fd04b6feccb35fbe4e9247791777d35ebfd2eeb1c822 | 95d1157890ecd9216826dd5e2b371e27298e7758afc3a6201fd90a3e82b349a9 |
| Replace | `Campaigns/Sands of Desolation/Mysteries/The God of Undeath.md` | 9b0523338926fdc732465933f07dfc7c13f872957d65d29ccb3ae27160b41146 | 10319854f43e67623a3254cc65f349fcd6eedd268174915b5cea48c451b32835 |
| Replace | `Campaigns/Sands of Desolation/Mysteries/The Longevity of Arcana Unleashed.md` | d9a8fe17d7c3bf2159745ae06ee0dcb2a32f2a8bfd26a7ce890cac98620807a3 | b494ddf72606674772c1c1699b603959206c911be974094934c6f9d6115eb9e5 |
| Replace | `Campaigns/Sands of Desolation/Mysteries/The Necropolis Death Gems.md` | 7f866ea7bf3dae3fcec5be1b884135b08549f7eb6882ce75ca92e62cb912abc4 | 5766cebf6a0f0516695c7b39fb14c097468d1f71fc47bcf768d1789840a71494 |
| Replace | `Campaigns/Sands of Desolation/Mysteries/The Necropolis Experiments.md` | 840b9047d0c9f1f5f264bd7110db56c537211d7fad906acf3142eee3f8cd7204 | 886e173186b7309312d4375bf7a1daea76b5e530989e8d14d74f670bfb0f5a1f |
| Replace | `Campaigns/Sands of Desolation/Mysteries/The Necrotic Spires.md` | 27fb9744d362aba2dfa56efbde973014772d51c08b55611cb1b87e8045f85d55 | e19cc9f010691765f359e8a6d3aee833037d594ffe329fe80c8a1bdfa6f06651 |
| Replace | `Campaigns/Sands of Desolation/Mysteries/The Purpose of Arcana Unleashed.md` | cbe95784d0e7f33029c8d7f3b115acbda75ad9f0841fa464ca51604b9a1925c0 | aea25094c3ad07d334b2606bef08d0b36bb55af92baf1ee941007a320e81c457 |
| Replace | `Campaigns/Sands of Desolation/Mysteries/The Regenerative Material of the Necropolis.md` | ad4b157b1dd1d707de4a3fc855f136b1020e56fbe9b1b18f16ab6caa4b7883f0 | 54740eb027bb79a464e0ec83aa9458d2b48b72dc3e712bda5cb113f60648342d |
| Replace | `Campaigns/Sands of Desolation/Mysteries/The Rejuvenation Engine's Potential.md` | 2eb87309cac7106ba38ac98b77d64711292d23482a7f2bc9620a1259a35c3a62 | d6e1dcd74f037dedee1729e24eda30d17a7cfb40911ea500665417f7c9aa678a |
| Replace | `Campaigns/Sands of Desolation/Mysteries/The Watchers and the Four Tombs.md` | 2d44c582b599910aab556f56c71ca1e72f66e04d9fa47b00c416840aa6523d9f | 22e468c95061aa6dee2b93d24851cdfd9f6d961d994907d73736fe74ab876878 |
| Replace | `Campaigns/Sands of Desolation/Mysteries/Thrax and Drax’s Draconic Form.md` | b14e174dade52e4c0d7d6bf2cc3221aef23257342a250c788c054493fb288822 | 261fe5bc264b052d251675deee61571044e6329393795dbfb7a62453a0e73639 |
| Replace | `Campaigns/Sands of Desolation/Mysteries/Waffles' Affliction.md` | 98940e2c63e8a3bf4d9348a5917a8f697c05f72e188af038e5d9ca257899b593 | 7f4afb4f41e0ef1349fdc558fe45190ef4e28f559861a6cbc3bc9f006f43324f |
| Replace | `Campaigns/Sands of Desolation/Mysteries/Wynn's Curse and Exile.md` | b64aebe4e8f59a44a23a039250b34aa42cc65a33aa2b624622fe7e9927e62731 | 72991f93a1f53ab78501539f56b8fcfe928e74e262682c7b487e986b1384ebc6 |
| Replace | `Campaigns/Sands of Desolation/Mysteries/Xerac's Iterations.md` | bfb1920f545ffaa5edd140485317c084d334a1ab4c61a942866841ad2e765ae5 | 1d7738e974d18985da3e0ecec2e8ffc803effbea889beb740e0689851749d287 |
| Replace | `Campaigns/Sands of Desolation/Mysteries/Xerac's Shifting Scales.md` | c4f34d31546f7d91cbcaea57682ac5a6afaf8604964395c60d57dfed2ae0bc0a | 56e5a5141e7a613242350fa2fb9c3f275c928dc0e055008210a52d4d5837c629 |
| Replace | `Grand Campaign Review - Progress Report.md` | b491878e002639fef12e63fdc15f62afb3d681b4a20f5b78297d6467367b9dc2 | fdcff2d685ff97e78fcc6f9a5967bba8eff99306d0faaa2b791aadd83fcf8f17 |
| Replace | `Reconstruction/Sands of Desolation/Grand Campaign Review/Master Review Register.md` | 99a078539a8ae00e7d53acfa0d4f50e8a349e0ddbec33b74d4f26a76e58bca27 | e3567fecf7290e62b455ef88edb458d7ae8790ad33babeff01fddd3f4dc1cbf7 |
| Replace | `Reconstruction/Sands of Desolation/Grand Campaign Review/Mystery Continuity Register.md` | 8f1f2f697b07837fb3658c1072780b6f1216d832b2f7b21e01a1981973799c88 | c86d88a3ad993f0487e814e11cbb318e54160bac6e4c621c821f1602f90d7dee |
| Replace | `Reconstruction/Sands of Desolation/Grand Campaign Review/Review Standards and Scope.md` | 4a2ba95388476c64cc4b20a80d20b1d5369d2a4c2d8f74703ea20c0f37040840 | ebd970af65844630cf4a73f8dcf715c147af310f531c5a9ef18d553878ac8ec4 |
| Replace | `Reconstruction/Sands of Desolation/Grand Campaign Review/Stage 7 - Pass 4 Review.md` | a1b0f417db0b40a6d5ecd5e080271dfbeecc00268e723a8bf4fb13943681c7fc | 4a8937fc67ef1f020eec53ce3ccc586b16075df97d8de38b30369fe2c4ca382b |
| Add | `Reconstruction/Sands of Desolation/Grand Campaign Review/Stage 7 - Pass 5 Review.md` | — | 5a8277ecd56d8c7a8856bcd910943f4dd1b9daade9fee977e8ac3eb70c399689 |
| Add | `Reconstruction/Sands of Desolation/Grand Campaign Review/Stage 7 - Pass 5 Import Manifest.md` | — | Self-reference omitted |

## Static QA

- 23 approved decisions, 22 record dispositions, 80/80 reviewed; 33/30/17 statuses, one approved status change; exact permitted metadata deltas only.
- All 607 populated metadata links uniquely resolve to appropriate types; body and register/review links validated. All 240 DataviewJS blocks and 80 alias controls preserved; dashboard source unchanged.
- Owner's Thrax/Drax history clarification preserved, no transferred historical membership. Private knowledge and four corrected discovery ranges recorded. No sources/journals, quests, other entities, templates, other-campaign, v3 or S91 migration edits. Historical S90 cutoff and S49.5 exclusion. No new, deleted, merged or renamed records; residual leads to Stage 8.
- Archive exact entries, bytes and CRC verified. No independent local import, Git commit, merge or Obsidian rendering performed.
