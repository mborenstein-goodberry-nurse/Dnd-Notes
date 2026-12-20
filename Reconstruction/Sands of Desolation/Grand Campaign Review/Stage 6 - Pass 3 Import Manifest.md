# Stage 6 — Pass 3 Import Manifest

Extract at the root of **SOD-Migration** after Pass 1, Pass 2, Quest Giver Display Fix, and Quest Giver Standard overlays. Compare baseline hashes for locally modified notes; do not overwrite divergent local changes blindly. No deletes, renames or moves. Open [[Stage 6 - Pass 3 Review]] for Live Review and local Git checkpoint.

24 Markdown files: 16 existing active Quest notes, one new Quest (Q031), five existing review/progress records, two new review/manifest documents. All 15 pre-existing Completed quest notes retained byte-for-byte. Baseline is Stage 6 Initial plus the four preceding exact overlays, not an independently inspected local Git checkout.

| Action | Relative path | Baseline SHA-256 | Overlay SHA-256 |
| --- | --- | --- | --- |
| Replace | `Campaigns/Sands of Desolation/Quest Board/Defeat the Hell Pit.md` | 57a2aa81b7df57df6570ba2e3586ce9e41889aa08821b01ea8f076f9c17ed340 | 8fb8dcae884830ee28f82b509704573b3423012500ec756ac3e968b96ddd57cd |
| Replace | `Campaigns/Sands of Desolation/Quest Board/Defeat the Necropolis.md` | 96f18763ef12b4e429b4961782367572be91f2d74988d10943cb0699b8f09bf8 | acabc4d2d7615a5ec88e4539c585e2c6c35a531979113ba08ac197b80a68c3fa |
| Replace | `Campaigns/Sands of Desolation/Quest Board/Deliver the Hemispheres to Queen Isabel.md` | 911de23679f1832c3f6d15c109f43f1cc5b3a1b38904ee4d87745cd3dcc4f13b | 981678cbf16a9504de6f2fc8a4a91eefe41e23e0a62542d3d12f8800eeb55f77 |
| Replace | `Campaigns/Sands of Desolation/Quest Board/Develop a Necrotic Weapon Module.md` | cb5aec5dd0d17f2097936c1718271fb9d71a2475a0f6e0daaade393210fb2477 | 75733d75fa1ae7ca42ab264692ea7cf4ff98d3b7a001841af0f26843f23ed64e |
| Replace | `Campaigns/Sands of Desolation/Quest Board/Find and Return Arthur.md` | 7f5ddf7dd8db4117b0205345bfb867b58f881bab6dae5e296fd99c6d49ef8128 | 2d156f947b2d3cf38d45dc06a4133b4aa87e1865e9aa3fcd358a76fe315f21e9 |
| Replace | `Campaigns/Sands of Desolation/Quest Board/Free the Raven Queen.md` | 881eac1e637f18a2c17eee41bd016bbe2edfc05933119fa9a0470b90eb93bea5 | 02cf0c30feff52fd1335bf9f352b3e4a8ba044c4ad475293b611bc1930e9f997 |
| Replace | `Campaigns/Sands of Desolation/Quest Board/Free the Souls in Phoebe’s Gems.md` | 809c948f9839418bcfc72e142b010a324c5a96b6056d573e95deab7a44906e6d | 8d7134701e3af2c491df51c5835fde3aa8d47525fa15e46efe3030b26874abd3 |
| Replace | `Campaigns/Sands of Desolation/Quest Board/Oppose the Undead in the Material Plane.md` | 2692da3b5c94a64a555c4897ad68517ff38ba3c479aac4db65123222dfd0d304 | 6b6b6f09e32bf898e7fcd93878dafc5da5d29e221b18b99bc33ded013b26bac6 |
| Replace | `Campaigns/Sands of Desolation/Quest Board/Recover or Destroy the Orb.md` | 48f7c554e8f823165a260dfbd2974300a0881ee7eef94f2701155588df9e9ae2 | ff26e0860403f96d9c00948f76634553291a725d40b7ae2c75e38d383f620792 |
| Replace | `Campaigns/Sands of Desolation/Quest Board/Restore Gork.md` | df847685ea3978f2e39ea997e18cd6e586ec671b09f6d467154e86969b7c66ed | 390bf9ea5ff6e10fe9236a4fb7632b442261439007cc679b2d53b0ce78bf45dd |
| Replace | `Campaigns/Sands of Desolation/Quest Board/Restore Isabelle's Soul.md` | 2b2e35fd3baa8128b1f6d490b415a9ee28b1cae9ca3bb8525d697fab9b47fde3 | c89c6717473a50128e908a5f7445f4a8c63eafe53e9cee643d9910853efb653a |
| Replace | `Campaigns/Sands of Desolation/Quest Board/Restore Waffles' Form.md` | 5f53fb1c265eb3600f61e0fa60fda226c9a658460e5d4befea9af59ec1500e7c | 9acebf44fdb9a007d873a955cb5832c05ab31888fea0278167eb0c3f9f70a8a3 |
| Add | `Campaigns/Sands of Desolation/Quest Board/Restore Weary's Soul.md` | — | c94d2fced0f12032e5250d9d2dd5dd39dab0173b6bf4b125c1df1c8416705dae |
| Replace | `Campaigns/Sands of Desolation/Quest Board/Reunite Thornwick with His Son.md` | c91b9826ff77b029108f4f0f1b2658387b68984d5c9122d99412b2a65bfa449c | 7cd424f67b4b8aa4993c25d367e2e704ec1ff28dc8b738c3df206b1d4db70a09 |
| Replace | `Campaigns/Sands of Desolation/Quest Board/Reunite the Kingdom of Sirvana.md` | 6532f7c986bd194244d958b35ebd86ba27e9808b1928656beff7a8fcdf613781 | 69a9f9ce16d48c47c40ee19a732c0b77dc7fc08fae3b8279e69f025001c3af6c |
| Replace | `Campaigns/Sands of Desolation/Quest Board/Save Astofen.md` | 7be66739d93fabfaebea2db4732b11c286e188db542c2f030b9b94cce6b70090 | fba4aaac9d0188c16a7733af2b57f6f4df132dee59bb3fe6efcab2aaeceebb63 |
| Replace | `Campaigns/Sands of Desolation/Quest Board/Sever the Planar Connection.md` | 1c13d3a2c7b768536d9b3842c46d08df8b811fe67c3fa95a1823d1fc26d57b49 | 91d694f5ca678e369ea7e776b34419ab9dde35fe81c5b66015a2b24283dcbcbf |
| Replace | `Grand Campaign Review - Progress Report.md` | 6bd2ae30820b24b75211bb014c16892d111795f496cb54edbcf1bbd6468ae0b9 | 0112d668395353571d0d4bdc397943c954b778f13372b8f2269e8c2f6d455adb |
| Replace (append only) | `Reconstruction/Sands of Desolation/Grand Campaign Review/Master Review Register.md` | 5d6e314478d432aa5b7a215fd543257d1634815d349b36101567794ad27b61c8 | 3b4ea036cdee1e282356e1bc63462f96952b45d702ce8bdf10122b8d2e051ce7 |
| Replace | `Reconstruction/Sands of Desolation/Grand Campaign Review/Quest Continuity Register.md` | 93194310c357580cfa48f3d2dd655f85d8a33da66578f9b5e8aef512619d1f17 | 138d5bd8209841fe936bdfb44159da9f1c926fa7e80c59d5e9f89eebfc51269f |
| Replace (append only) | `Reconstruction/Sands of Desolation/Grand Campaign Review/Review Standards and Scope.md` | b77ef21cb882e637cf1ba02c3290df674a0bb8747bee22df5d46d97eea11947a | 4e330469ee37ec5dd25a8adf8de08156d03ba5d642af997b074e608cf8a81424 |
| Replace (append only) | `Reconstruction/Sands of Desolation/Grand Campaign Review/Stage 6 - Pass 2 Review.md` | be08c9a01563716183e9594906f18fc2b8007a7ae624b6c1376eb364d999fcb4 | 8b2d34756db0b9d42dc31062408c3e978a1fa3a5010d49f9b8736dc2aea25f36 |
| Add | `Reconstruction/Sands of Desolation/Grand Campaign Review/Stage 6 - Pass 3 Review.md` | — | 2cd38c01ad0dbe180c78074054f036a0f5549573f34f3997fda1f03c3ed384d1 |
| Add | `Reconstruction/Sands of Desolation/Grand Campaign Review/Stage 6 - Pass 3 Import Manifest.md` | — | Self-reference omitted |

## Static QA

- Unique stable Quest IDs 0–31. All 16 existing Active and all 15 existing Completed statuses retained, Q031 added Completed: 16/16. Existing changes limited to approved summary/chronology/related links; Q008 subtype Other; Q009 priority 5 and party omission; Q011 Shared; Q013/Q016 Narci. Existing aliases, dates, other metadata retained.
- All 32 quest infoboxes use approved empty-giver fallback, aliases control and status toggle; frontmatter parses, keys unique. New wikilinks resolve by exact path or unique filename. No separate pending objective on completed Q031.
- Actual board queries select Q013 by priority then number; remaining active groups: 4 Shadowfell, 7 Material Plane, 4 shared/unassigned (excluding Q013). Completed view 16, Q031 first by descending quest number; no dashboard source change. Rendering and Git status not independently verified.
- Register, prior review checkpoint, standards/master append-only and progress report updated. No other primary records or template edits; nothing from S91 gameplay incorporated. Pass 4 pending owner Live Review.
