# Stage 6 — Pass 2 Import Manifest

Extract to the root of **SOD-Migration**, after the owner-approved Pass 1 overlay. Do not overwrite local divergent changes blindly; compare baseline hashes. No manual deletes, renames or moves. Open [[Stage 6 - Pass 2 Review]] and complete Live Review before proceeding.

## Exact inventory

20 Markdown files: 13 existing Quest notes; five existing review/progress documents; two new review/manifest documents. Q000 and Q019 reviewed unchanged. Baseline is uploaded Stage 6 Initial plus exact Pass 1 overlay, owner reports import and Git checkpoint.

| Action | Relative path | Baseline SHA-256 | Overlay SHA-256 |
| --- | --- | --- | --- |
| Replace | `Campaigns/Sands of Desolation/Quest Board/Collect the Mechanical Wonders' Enchantments.md` | 0045e074fb4133772c71012849714196f998a79dce6d8eb4a6aba2efc2f3c17b | 498a3fc8586bc9c62a60e2b113494e8fbfe9e6af5d12626a42bcc6871552dead |
| Replace | `Campaigns/Sands of Desolation/Quest Board/Escape from Ingrail.md` | 861731477359eea9d73efc5dde3b6eac0348ce16aa4cc2c55db5eeff9b4c7877 | 5c536a2f3126c20ed5a740fddf50212413945c65f0b56bfce39d42a71cb4645b |
| Replace | `Campaigns/Sands of Desolation/Quest Board/Find Weary's Family.md` | 5571213d401f84ae7c6d008cd0a1c5c74721c78bcdcb62035bfba07c1ab229ac | 28261db1f7dc6e2e0b30befd30e40166cab37da33ef902f35c256ead461e486d |
| Replace | `Campaigns/Sands of Desolation/Quest Board/Find Wynn's Home.md` | 22386bf6256b6184fd3c981599254b591ab83d53ea40ede6898bbebff2d34635 | db74ca5d0d23356f250cddf90461dc858a7ce11b013cb7977bbd439b67453f08 |
| Replace | `Campaigns/Sands of Desolation/Quest Board/Find the Castle Ravenbrook.md` | 5e250d22069026be3523766d564d45b55a518e437b6939d05891a1d563eb7ac7 | aec38856768200dd07b08c8761f9f4957500d699f54665398fb6918303f2a7ef |
| Replace | `Campaigns/Sands of Desolation/Quest Board/Find the Hidden Relic in the Caldera (2 of 2).md` | 5cad3b34f99a428ca1596232df368f18f35f4d5e930ab0d817c5fda85e4fc6c1 | 544d7f471fc9769dead76c6d0a1989a76422e5eab3c60b95a153746f3b77aba3 |
| Replace | `Campaigns/Sands of Desolation/Quest Board/Find the Hidden Relic in the Towers (1 of 2).md` | cbb147499ababc5a725848afe34331f4b1a6f0108ed0e34b54454fdb127d71b6 | 25a376410595a13e1ef2e7406dea647ae23121ec9f51899368671f3d005175de |
| Replace | `Campaigns/Sands of Desolation/Quest Board/Reclaim Weary's Keep.md` | f554ab65bfddc19632ccee6b8d19d6c67eed24641e95230ec4ae9de3918da81a | 31f0f1f09c60ef1b3bb046e0caa7bb6e9ee76a05b492f0195e8f354b2b75990c |
| Replace | `Campaigns/Sands of Desolation/Quest Board/Recover the Mechanical Wonders' Stolen Equipment.md` | b80a4c6be3584c8c9bf5aeeb2249633d8486cc068567606995bdc1d51532915c | e25eae92b254b383de3a342260f73f981e8aa43d727e7e124a4af43a80b0ba4b |
| Replace | `Campaigns/Sands of Desolation/Quest Board/Return Queen Isabel.md` | fe5a3caaa3fb060da123e11feb8253d05c4e2cc3986769db161557b607275d8d | fabee2f7cfc41dfbdba66909b853d797fde5522ac3a351fc817457539e604c37 |
| Replace | `Campaigns/Sands of Desolation/Quest Board/Secure and Free the Core.md` | 19e5c756dffb78b2e07d02edfc32f8b8967e9ac544a9f5623a4340d83c58d790 | d1c0c704ad8869554aded147b79ae498538c7e9870c28377bcbf7082e49fadb2 |
| Replace | `Campaigns/Sands of Desolation/Quest Board/Survive and Defeat Biara.md` | 282ecbb6cb7e3e02c039b50e8f23e9dbd65bd5a9b4000af923f75d66011433dc | 3389a4ff308063b6ef9dfe86d4ddd9fb218a90a25bffc4a314dac658afe73afc |
| Replace | `Campaigns/Sands of Desolation/Quest Board/Unite the Griffin Empire.md` | 591d77a44bfd2aa142a1f676696b2f177b5a0363a9a81c92fbb8e3ddeac29bae | d4fb45ef39cd42e39e084a7b43835173d1911ee52eb7dde2f84e03e2488ed24d |
| Replace | `Grand Campaign Review - Progress Report.md` | 97c4cf69732927aee61bb9d60ce59de56b39f52b28db4a382a1015990a8c22ab | 6bd2ae30820b24b75211bb014c16892d111795f496cb54edbcf1bbd6468ae0b9 |
| Replace (append only) | `Reconstruction/Sands of Desolation/Grand Campaign Review/Master Review Register.md` | e7833ac25c0f8781b248c62989af6edeb4cc00bd5eba8960fd2a5589634ed574 | 5d6e314478d432aa5b7a215fd543257d1634815d349b36101567794ad27b61c8 |
| Replace | `Reconstruction/Sands of Desolation/Grand Campaign Review/Quest Continuity Register.md` | 3bb4a65514f56f311f06da98ec7e6406d9e9c77a84103e3cd23f5fb5d547ac9e | 93194310c357580cfa48f3d2dd655f85d8a33da66578f9b5e8aef512619d1f17 |
| Replace (append only) | `Reconstruction/Sands of Desolation/Grand Campaign Review/Review Standards and Scope.md` | 46563a2edf9dbd87a1a0fc29977c7b4452061e16fce1efef057b8db6c2204447 | b77ef21cb882e637cf1ba02c3290df674a0bb8747bee22df5d46d97eea11947a |
| Replace (append only) | `Reconstruction/Sands of Desolation/Grand Campaign Review/Stage 6 - Pass 1 Review.md` | aa147a4cd35d18b88666aae9c4e46b66b4bdaf79d7ba7a4c1fdff94bf0f84eab | 41d89fa5c51a334fbad25167f8bf43ca26818d1051c679bfaf1adb227eb968db |
| Add | `Reconstruction/Sands of Desolation/Grand Campaign Review/Stage 6 - Pass 2 Review.md` | — | be08c9a01563716183e9594906f18fc2b8007a7ae624b6c1376eb364d999fcb4 |
| Add | `Reconstruction/Sands of Desolation/Grand Campaign Review/Stage 6 - Pass 2 Import Manifest.md` | — | Self-reference omitted |

## Static QA

- All 31 quest numbers and paths retained; 15 Completed and 16 Active unchanged. Q013 remains highest-priority Active by established priority then quest number logic. All 16 Active records byte-identical to Pass 1 baseline. No dashboard changes.
- Exactly seven subtype changes per approval; no priorities, owners, party assignment, status or questNum changes. Q000/Q019 retained unchanged. All 31 alias controls/status toggles retained; changed YAML parses without duplicate keys. Narrow related people/mystery links retained previous values and added only supported relationships. All newly added wikilink targets resolve by unique filename or exact path.
- Rewards/quest boundaries reviewed against historical records; no new lore or forced resolution. Sources, journals, item/character/place/mystery notes, templates and other campaigns untouched; no new primary notes.
- Register updated: 15 reviewed, 16 queued. Prior Pass 1 Live Review checkpoint recorded; Master and Standards append-only. Root progress report reflects current checkpoint.
- No owner-side rendering or local Git operation performed; Live Review pending.
