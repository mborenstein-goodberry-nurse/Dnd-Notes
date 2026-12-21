# Stage 7 — Pass 2 Import Manifest

Extract into root of **SOD-Migration** after the Pass 1 overlay and accepted local Git checkpoint. Baseline is Grand Review Stage 7 Initial plus Pass 1 approved overlay. Compare baseline hashes before overwrite; preserve divergent local changes. No rename, deletion or move. Do not import to Production.

## Exact inventory

21 Markdown files: 13 revised Mystery notes, six existing review/progress records, two new review/manifest records. 4 reviewed Resolved notes are unchanged; all 63 other mystery notes unchanged.

| Action | Relative path | Baseline SHA-256 | Overlay SHA-256 |
| --- | --- | --- | --- |
| Replace | `Campaigns/Sands of Desolation/Mysteries/Diane’s Altered Memories.md` | 0af243c7e8d2611327bc317297b4de28e91d2f345eea0cd17ac43039282ccd43 | a156f7376e410e030a7773cfe4c09118fed5db44975d84f94ee8b87052159791 |
| Replace | `Campaigns/Sands of Desolation/Mysteries/Falatir's Search.md` | 2ddfd611b28359faf77d94d31f54282b296d08df06a1b0ef3f39c710a23e645c | 7e027a715f89da377c62bd19051c316b2df03cb5adc0454b7d30da5d83a55b3c |
| Replace | `Campaigns/Sands of Desolation/Mysteries/Gideon and the Sovereign's Alliance.md` | 040d89f5733ef96149c6873842689b11b59c7bb8ebf862a7c59c56e15f85aac8 | edfb0178d87da772483d0fe13aa5a6e9b4ab908672cef834be35f83f95952791 |
| Replace | `Campaigns/Sands of Desolation/Mysteries/Kris’s Missing Years.md` | 18bbc2a29c9871955bae6b060fc8ef97fdeec064a86a633fed207727cc6f5c02 | 940e6cb662dd0dfdd43d42a925eb828bbf7284187c0d11c9edf09917f6615e3b |
| Replace | `Campaigns/Sands of Desolation/Mysteries/Queen Isabel's Transformation.md` | 22d3ae47094050246b3bd7344d1ca4d6615be4a1163aefb8131ce0365970ee29 | 406da340467c780b9245444bcca02d406e7524c6d3eb27c33ce12218b0d77886 |
| Replace | `Campaigns/Sands of Desolation/Mysteries/The Curator’s Corruption.md` | 219ac9de553540b3ff160b96619919f0bfb7c4de877e08147df5b9074d5d1867 | c2e16a45f29daac595fbbb98247c946f35025d949b2870bb0303ffb5a1e61fa9 |
| Replace | `Campaigns/Sands of Desolation/Mysteries/The Disappearance of Weary's Family.md` | 0a5d9c9ecc0ef421397bb6f4d0b8941ca4a2183ac1b382cf5b4b2100e269251f | fa2c4ba676461473fce809adc2386a8868e79cf36654f99a6274b635403b2f2e |
| Replace | `Campaigns/Sands of Desolation/Mysteries/The Hemisphere of Gideon.md` | 03ff1cf996fa28f5e0eeacb522457bb3ed622cf46484d1254829871fd96ab5f6 | c87ed66073caa0a037eb4610e80f68ac9046536424e33825b668332cf5d19774 |
| Replace | `Campaigns/Sands of Desolation/Mysteries/Thornwick’s Capture.md` | 06d3d1d8f180e53f1176d10b2884fc5f872cd69b8a2e22a6c2bda357d01140a5 | 6abcec301a1aaa79ab62738783d256ff329248498042d9ff39db468111f6f70b |
| Replace | `Campaigns/Sands of Desolation/Mysteries/Weary's Vision of the Tree of Life.md` | 9bdd905762b8ddfd1a64d9422591757423d2491fdc53e3f11d64bb497d0462a7 | 104d5cc12a81b3cb8339e21375e3e8a3049919a4609727ed8273717d04b00f6b |
| Replace | `Campaigns/Sands of Desolation/Mysteries/Who Devastated the Outskirts Settlement.md` | d40204acc0df5a391c27969a8eda5431d8f1c0b7fc292d10ebe8bac13ababbf7 | 1effb0531aa1b573335a045ad2c749497a2147c6539df4a7be18deaa447f2974 |
| Replace | `Campaigns/Sands of Desolation/Mysteries/Who Is Amorpha's Dream Visitor.md` | 048d04b8f22fb78c735aef203309748b5f9ba1c91ffe435a9afd755fa9b21f8b | 9f2aa3bdc3804bd58ecbe2db42b02f0b4e4fe6cdff33e15028140571dd46ef28 |
| Replace | `Campaigns/Sands of Desolation/Mysteries/Who Is Billy.md` | dc47e5df2ff523ab8b28565f99003cb2acd2c1c6193ef1a14bf672da1db80c3e | a1fec2b9183f93413f4c6420b799b2d59b15d282a1fa8e1205f9e7d7e3af644b |
| Replace | `Grand Campaign Review - Progress Report.md` | e25a6a5a96658afb93f58ffd1cb8eb82d6675bc82c4009285884441ce66af397 | 2875836608b1cd4b5dcde389e7e2776955dfbef5519fd3326c0e3f87b33db578 |
| Replace | `Reconstruction/Sands of Desolation/Grand Campaign Review/Character Continuity Register.md` | c3619fab8c7d8f318dc6eb27649bd575fbf6dda8f9a0f4fb1525718961a04f07 | 4054a374dcbdfbe13506a5a0acc0a28c80b41aca883e3db86a7cb7b8f73e195c |
| Replace | `Reconstruction/Sands of Desolation/Grand Campaign Review/Master Review Register.md` | 5bf4174262931230fae1c9ecc0b3cc87ca06503cffc08c993813ab36486fbb62 | eb3dad5baa0794b06a334ec8caa521111f4ccdeef2e4b0bcb42e60a45c33d984 |
| Replace | `Reconstruction/Sands of Desolation/Grand Campaign Review/Mystery Continuity Register.md` | d26e72c8656e127a46ab2b213196a254345f1ff0a89a542dab3229c97148728e | b0d54361d8876cd5d6bd1d9be8af39ee0bd5c06840cc22c3241813b051e9e930 |
| Replace | `Reconstruction/Sands of Desolation/Grand Campaign Review/Review Standards and Scope.md` | bd02fbcf915c0b144d7ddecae209d32d998371f38f91b9532f72a2b2f31b21a7 | afcba63b4e657256717e2483ddfa48f45177951699d4b5d5db0494a3a7adb645 |
| Replace | `Reconstruction/Sands of Desolation/Grand Campaign Review/Stage 7 - Pass 1 Review.md` | e4c7cc05f5f4a37024848e49c68da9f1b220b2208a0dcc2f4162bd47d8dd8b81 | b12a2f93cdbd33270c7347d5341805643a0266fdb9b9a70f9ab59bf0b3c42199 |
| Add | `Reconstruction/Sands of Desolation/Grand Campaign Review/Stage 7 - Pass 2 Review.md` | — | 5a93f798efc55070cd4d43db31c38967512567db608194f6d24a0494206c9495 |
| Add | `Reconstruction/Sands of Desolation/Grand Campaign Review/Stage 7 - Pass 2 Import Manifest.md` | — | Self-reference omitted |

## Static QA

- 17/80 substantive dispositions approved, all 17 Resolved remain; 34 Unresolved / 29 Partially Answered / 17 Resolved. All stable IDs, titles, known discovery anchors and status fields retained.
- All 80 parsed before/after metadata compared; permitted delta only four summary values and four Thornwick association entries. No duplicate targets; 604 populated references resolve uniquely to appropriate record types. New/revised primary body and register/review links statically resolve.
- All 240 individual DataviewJS blocks and 80 alias controls unchanged; viewer/homepage sources byte-identical to prior layer. Local rendering and Git require owner Live Review.
- CC111 narrowly clarified undated confession. Pass 1 approval recorded, Pass 2 provisional event-based vision standard and v3 deferral documented. No new or deleted primary notes, sources/journals, unrelated character records, other campaigns, quest/template/dashboard or S91+ changes.
- Archive entries and bytes checked against generated files, CRC test passed. No local import/commit/merge executed.
