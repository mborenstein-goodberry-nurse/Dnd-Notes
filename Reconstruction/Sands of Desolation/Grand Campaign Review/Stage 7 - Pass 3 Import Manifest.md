# Stage 7 — Pass 3 Import Manifest

Extract into root of **SOD-Migration** after Pass 2 overlay and accepted local checkpoint. Baseline: Stage 7 Initial plus approved Pass 1 and Pass 2 overlays. Compare baseline hashes before overwrite; preserve divergent local changes. No move, rename or deletion. Do not import to Production.

## Exact inventory

24 Markdown files: 17 revised Mystery notes, five existing review/progress records, two new review/manifest records. 3 reviewed mysteries byte-unchanged; all other 60 mystery notes byte-unchanged.

| Action | Relative path | Baseline SHA-256 | Overlay SHA-256 |
| --- | --- | --- | --- |
| Replace | `Campaigns/Sands of Desolation/Mysteries/Collin Moore's Allegiance.md` | d693f3b38666e5ea9b13d75f3224d4d5247aaf95cbba5ed9354231253cb82c12 | fd89fc4d5e49b3da347fb7c8ad86f93356b6eb7a273fc52c0e05ab40b4dffa50 |
| Replace | `Campaigns/Sands of Desolation/Mysteries/Gork’s Soul.md` | bb4e353b8b13bf74405c24fb0fd07a0cb1141d0c41b54bd240640cdec1942887 | 1fe6855b9efd455b39ea832703da14a167b493d1a1251c9766d0f74582af35c5 |
| Replace | `Campaigns/Sands of Desolation/Mysteries/Graves's Concealed Apparatus.md` | 2be9c5e09efb73b97200961766e7df29d386415bbbe234f75e445cff6f0ec226 | af1598d274ab7e1b3f114cb8ba3d91de3581a1290fd7cc68a240347f04d1a6ce |
| Replace | `Campaigns/Sands of Desolation/Mysteries/Graves’s Son.md` | e5095eafb590cc70a9e3b32b578b763f1b4586b2604aadb17e8fd8b05b66ee8d | 39c2f8b85962b9322fb6e4668ce8096a4e07ed14d000cdb9df404b0368d6192d |
| Replace | `Campaigns/Sands of Desolation/Mysteries/Jimminey's Infernal Contract.md` | 52402c11d66a516ae3750801000ce57887362847df4d768a17b9bc42acf4a450 | 4722bccb9507594beaece45e347fa89cf49e7ff00c53987a71d520aef9f3a691 |
| Replace | `Campaigns/Sands of Desolation/Mysteries/Owlbear’s Vision of the Past.md` | f9cca13655c81902286375cb2a1f2669058593e81e2fb9c4b8a11dd4c50be238 | 7729c09fe8f3bba833f223dbd6d03bae42a5ca506c457f3146b66a61a8d5a789 |
| Replace | `Campaigns/Sands of Desolation/Mysteries/The Burning of Diane’s Home.md` | 49dca70c603055878202fca8b66fd6310b8543ac1b97274fa23d3a4e2e6d60b2 | 2c0acc2a658a2e07bcf3f581776614713ef291c4d7ac5540cb07e00a299bd9d8 |
| Replace | `Campaigns/Sands of Desolation/Mysteries/The Disappearance of Mirage and Jingles.md` | 8a63b1a2f788977866bdad9c5ad6ea9ee19ef04022a63c7d76029ebe573ff4fb | a4cfdb5b9b6d7b4de2ae5802f83b1a708d6fb0795c84ef52a86c17ea27cdd294 |
| Replace | `Campaigns/Sands of Desolation/Mysteries/The Identity of Soren’s Mother.md` | 1e4b197cc188be1552133343b2dc191dadfd3b4038c38dd65ace1b5b00a2d919 | 395435818d64fcb02926db23c1473e57d5566d7b5a0bbfd52ef34adff3c11f48 |
| Replace | `Campaigns/Sands of Desolation/Mysteries/The Separation of Arthur, Damien and Soren.md` | 5c8575e8f66e2bcfeb1f836ed6c1ac39eb456bb183fbfc18935f0e9829cbbc66 | 64032cd003adc6bb2ab886d7dd65568983d024d69b79f4e4bb9948574a66c0c5 |
| Replace | `Campaigns/Sands of Desolation/Mysteries/What Became of Falatir.md` | e9e0e82089e4c68e87a3804189cfa1309b2fc54d791701c8fc682bb62cf8818f | af8b5d6687840d9099089ed09fd332b2d89245470787ba0ffeb112a34377412b |
| Replace | `Campaigns/Sands of Desolation/Mysteries/What Became of Havoc.md` | 1df15ba2dcb73be839fbee5df0384864e72c1a608d719f9afee1465aa62f7d05 | 0b041440d4133dfd7b8ba09a87cc21f4c4d10a246bd2a699191210280f7ebfaa |
| Replace | `Campaigns/Sands of Desolation/Mysteries/Where Is Thornwick's Son.md` | 3a3e62cf8188a53ba19bc6e882a2547de25ad65c65b0d7e6b2bff6014c18d7ce | a3ee0547586ba2d0216e6cf12d908a2db479b9026e41e2312506967bd5d02cc7 |
| Replace | `Campaigns/Sands of Desolation/Mysteries/Who Is Pursuing Jonks.md` | 0af7070cf47a8e5fb45d663bb07163619d14b34264a1d96c52808964b4873af1 | d184e22d489757c7e8b1a9cc2ecb666e657e5b58d865d0d58572f1d4eb3a21d2 |
| Replace | `Campaigns/Sands of Desolation/Mysteries/Who Is Pursuing Qhira.md` | c84dc3a9beee3d67c5061533d7273489f20d6b0f202485bd881d8c6175d4b8a5 | c0852e3d86a4d778518b816c80827ed9fa9edd22046f79529b7ba8775c43485b |
| Replace | `Campaigns/Sands of Desolation/Mysteries/Who Sent Diane the Sun Home Note.md` | d071846a0690b8bbe845f844a47dbd87df968b3642ea79a7c1eb32f543a9147f | e274772e78de4aa0d0a0b7313e5f64a3df5739572331a070aeee2eabb2fa1c60 |
| Replace | `Campaigns/Sands of Desolation/Mysteries/Who Warned Diane at the Foo Fighter Border.md` | 130d130797fd16cf3e724455056978d704900f0fe61845c30570fbe628a3e1b8 | 955537dae48268e61f16688728d463649c69cfd691b3ade919fddbb2f1b9e094 |
| Replace | `Grand Campaign Review - Progress Report.md` | 2875836608b1cd4b5dcde389e7e2776955dfbef5519fd3326c0e3f87b33db578 | 234b85f2157c4566098ec6c49c28da05880167e6bd504cc5ad94317bdcaf0dcb |
| Replace | `Reconstruction/Sands of Desolation/Grand Campaign Review/Master Review Register.md` | eb3dad5baa0794b06a334ec8caa521111f4ccdeef2e4b0bcb42e60a45c33d984 | 2d29d73b0f918e5f2b2f1ad7a0c2ade78262e8c2de3291f85fea72156dfb2590 |
| Replace | `Reconstruction/Sands of Desolation/Grand Campaign Review/Mystery Continuity Register.md` | b0d54361d8876cd5d6bd1d9be8af39ee0bd5c06840cc22c3241813b051e9e930 | 48f7e1f8b0b16bb07708d52a94c9a9dd3851166a8d6e64d14154ad11a5263bad |
| Replace | `Reconstruction/Sands of Desolation/Grand Campaign Review/Review Standards and Scope.md` | afcba63b4e657256717e2483ddfa48f45177951699d4b5d5db0494a3a7adb645 | 3dfa839fc1c44f5dce2c8143adf342a6fc353abdaae2af2c02ab89c29ca22bcb |
| Replace | `Reconstruction/Sands of Desolation/Grand Campaign Review/Stage 7 - Pass 2 Review.md` | 5a93f798efc55070cd4d43db31c38967512567db608194f6d24a0494206c9495 | 3ed32b4cd2fb9cf2866b770b776646cd3e53a745bc964ebe9fa5cd2264d72709 |
| Add | `Reconstruction/Sands of Desolation/Grand Campaign Review/Stage 7 - Pass 3 Review.md` | — | 7c6ad048dc2c857982e482ab5dd2b598527cfd60536e534f0ba83af416d16f82 |
| Add | `Reconstruction/Sands of Desolation/Grand Campaign Review/Stage 7 - Pass 3 Import Manifest.md` | — | Self-reference omitted |

## Static QA

- 20 approved dispositions; 37/80 total substantively reviewed, status totals unchanged (34/29/17), all stable IDs and note paths preserved. All 80 YAML objects compared before/after; exact approved field delta only. Graves apparatus anchors S15/S15.5, all others unchanged.
- 607 valid populated metadata links, correct record types, no duplicate associations. New/revised body and register/review links resolve by path/name/alias. All 240 DataviewJS blocks and 80 alias controls unchanged; local display/Git require owner Live Review.
- Approved private comparisons/summary/metadata changes and evidence attribution documented. Pass 2 closure recorded, S90 scope, S49.5 exclusion, live integration after Stage 8 and v3 deferral retained; no new gameplay, source/journal/quest, shared template, dashboard, character profile or other-campaign changes.
- Archive exact entries, bytes and CRC verified. No local import, Git commit, merge, or independent plugin rendering performed.
