# Stage 4 — Pass 2 Import Manifest

Incremental SOD-Migration overlay. Import after Stage 4 Pass 1 and its Live Review Fix. Historical freeze S90 / legacy S94; no S91 data. No deletions or renames.

**55 Markdown files:** 38 reviewed Place notes, five new Places, two previously reviewed parent-place link edits, five journal link-only edits, one quest place-link update, three review records and this manifest.

**Static verification:** 70 Place records in cumulative view, 93 stable register IDs, alias control and list metadata in all 43 Pass 2 Places (plus 25 Pass 1 Places); no new unresolved wiki targets in changed content (dynamic Dataview strings excluded); parent graph acyclic, status/parent targets resolve, existing Dataview blocks preserved except addition of standard infobox to Quicky Licky Grove. No new map coordinates, changed artwork, quest status, transcripts, or post-cutoff game-state data. Local Obsidian rendering and Git import remain owner-side. Newer Production-only supplemental clarifications remain for reconciliation/integration.

## File inventory

| Relative path | SHA-256 |
| --- | --- |
| `Campaigns/Sands of Desolation/Quest Board/Defeat the Hell Pit.md` | `033ef24432e04ef382eb51378acade31cdc37e97c28bf896b25dfc919703dc86` |
| `Campaigns/Sands of Desolation/Session Journal/All the Homies love Garth the Guild Guard.md` | `88ff5495950406123d8008c3b20b6517b00bf94e7a32718a4b542c4d156c27a8` |
| `Campaigns/Sands of Desolation/Session Journal/Blueberry Weary.md` | `5bf1d955d6098614cdd073a6b3822958beacd02c5d74263208ba9ccdaa1738e4` |
| `Campaigns/Sands of Desolation/Session Journal/Old Friends, New Allies.md` | `2f95002b828605695c703fa1a4e3c50952b5c5156251cf60d4bd9cc3bd0b89d5` |
| `Campaigns/Sands of Desolation/Session Journal/The Session of Surge.md` | `7a89b919dc1b15bacea465d0c99121bdb10b89ea1d576e2dad2dd061c3e5a2cf` |
| `Campaigns/Sands of Desolation/Session Journal/What Goes Up, Must Come Down.md` | `ff699382e54bc235173593c5430a11f4a9c654d003217d693f380dc23ab9b0c7` |
| `Reconstruction/Sands of Desolation/Grand Campaign Review/Master Review Register.md` | `3b68efc8582cd18238450be77254e46025b6188141cdd94712e65e7ddad625a2` |
| `Reconstruction/Sands of Desolation/Grand Campaign Review/Stage 4 - Pass 2 Review.md` | `304d07772ac83461872dc2528d5a5d7088e44408c4e70b9b66a199a76cdcb9fd` |
| `Reconstruction/Sands of Desolation/Grand Campaign Review/Worldbuilding Continuity Register.md` | `49eb070ce0bbf5b047cc8c430bf183e8d94c368fa1fffc8f73739370b1cac81e` |
| `Worlds/Astodan/Places/Anvil's Flame.md` | `a195215bf0d2f664efd7bb275460587e45249fb8e2d6ead63f5f244f765dfa94` |
| `Worlds/Astodan/Places/Arthur's Family Farm.md` | `2345f7bd1003fb2928049ce815d77a0019551e117ba24e76ce90208bbb344a7f` |
| `Worlds/Astodan/Places/Arthur's General Store.md` | `077aed89cd1f94c28221dccbd7913d06bcbbcfc55fc0073c15caf0915411ed91` |
| `Worlds/Astodan/Places/Bloomsburrow.md` | `82dc36036107524730e9544430f9120ffde3738fb7c5ad057274dc3d370de2b3` |
| `Worlds/Astodan/Places/Castle Ravenbrook.md` | `bd2f18cc33f3084ac066da113d3d6f881cf0b772b6031809382a04e2ed9eb921` |
| `Worlds/Astodan/Places/City of Brass (Shadowfell).md` | `3cb881e11f2f5c2ea891d5af04a6c3fd58332c4ee72773f4467e4a16fd15a371` |
| `Worlds/Astodan/Places/Critterer Crawlies.md` | `4fb122f2ef6971e0f9111b6ce0c4f9d1562e8256015bb7fcbb50c605b324ca42` |
| `Worlds/Astodan/Places/Crownsburrow.md` | `9239794b6d3e9f02e4de24c33c882f76054bed2b77687b1cc2522c5879c1e97d` |
| `Worlds/Astodan/Places/Drinkie Pad.md` | `21e2644863edbd8c514aa051297638c8ca3529a764c808ba8c1132493d340b46` |
| `Worlds/Astodan/Places/Dwarven Forge.md` | `e7c01faa59d837f6d0017dcda6e240eb3e166c201b6c34c3452770f408ed1902` |
| `Worlds/Astodan/Places/Ember's Rest.md` | `d90aeda7f22e1559cbe0be5b79f0fe3a15315d26853507795c52a0ca67625e8f` |
| `Worlds/Astodan/Places/Gaia's Cradle.md` | `652cfe57f3bacdad4f93e267a1c86939ff9f5f2ef35e873f5e0af1041df4c348` |
| `Worlds/Astodan/Places/Gavin’s Manor.md` | `c7066616cea7193b98ff71c79d1622c2efa2f6ccf9fcc56e627e41cdbeb200c5` |
| `Worlds/Astodan/Places/Gilbert's Guild Gate.md` | `7b395997ad964a81dbc16433db77381f4fb9813977f2059185cf3fd31c047e88` |
| `Worlds/Astodan/Places/Goldsmare.md` | `8610d726ecb4113441b3f4d8d411ec8f7884b55f2be5311745f99d7b40cad414` |
| `Worlds/Astodan/Places/Grand Exchange.md` | `a8bc19ec93a8a855865883f32eac8454959c2710ce0649a54a3a01edd07d8822` |
| `Worlds/Astodan/Places/Griffin Home.md` | `825e8a616913fd4ad99fce2e5a062213d7cad1588ee97f63a1d553d2e5ebe4b5` |
| `Worlds/Astodan/Places/Grobnak Peak.md` | `fe2a2382622019528e1da63dba5dc38a50f4b6d1b0761881e5d47c0b84180b04` |
| `Worlds/Astodan/Places/Hallowed Bastion.md` | `adaf87c7254650cbb1e46e57a61ae94062e9f7706eca84f1e7803bd732b5e8fe` |
| `Worlds/Astodan/Places/Hell Pit.md` | `e4610567398a664a1a862c4bddc02fbbba1a0ce498cec3de344048107e0928a5` |
| `Worlds/Astodan/Places/Helm.md` | `76ea3778f05c1c17bfe47b2996dcdd80ca1e87b18c778faaf318bad6db96578b` |
| `Worlds/Astodan/Places/Infinite Mausoleum.md` | `173a73c579e27bf68bc6eaf361892932c59881f44df40b335776cc7089d4fd20` |
| `Worlds/Astodan/Places/Ingrail's Estate.md` | `98307f745bf2772316b72d2874760be13c8fb2a97f8ed02048034038ac1f195a` |
| `Worlds/Astodan/Places/Isabel's Castle.md` | `51b145a230f6bca0cad2cede1bec5cdb56369339a62c1ecf4e005bbf438fdc9c` |
| `Worlds/Astodan/Places/Leechway Path.md` | `9fc0b93aa53b4d6207a4bf08bb63c09c9f3fbbf33ba17993e083d4aed7526960` |
| `Worlds/Astodan/Places/Loins Tavern.md` | `9c2914f8621f828f6d56883391b1d4bec874e69c07293d9e72239cf869be4403` |
| `Worlds/Astodan/Places/Luciferian Caldera.md` | `a8c7da368fbb6ee95b6a9397f69e87175c0089e4f325910d96db40132871d170` |
| `Worlds/Astodan/Places/New Phyrexia.md` | `8028439988f1003cee277271f5eb3ab503156df6c11c6d627ed222a29e27199c` |
| `Worlds/Astodan/Places/Oakshire Woods.md` | `a10d13e4278267f3ad62f0e90020d1bd465773aa994c8a8473b27832cb3c5651` |
| `Worlds/Astodan/Places/Pirate King's Castle.md` | `b805abf7d385642b9046fa8fbc24626b202e5e1800590dccb63bc80e4b79b5a0` |
| `Worlds/Astodan/Places/Prancing Pegasus.md` | `a989dbccfc7f39f40f856f8928dc6f07bdd6888052c63c48d16ae93349b0c1dc` |
| `Worlds/Astodan/Places/Quicky Licky Grove.md` | `81657dfc16e32da2639be01e9dc3adbe6fde9feb8235bcc7671eb052981a78bd` |
| `Worlds/Astodan/Places/Renline.md` | `5c5d966f5dcc03b739fe4ba7243175cb495387dab7eb7d5c66664c74a284bf00` |
| `Worlds/Astodan/Places/Sparrow.md` | `2e4b3b57fe257c7ab8fed125317557fb1846aacda97ced98ea56ea80cd1c2484` |
| `Worlds/Astodan/Places/Tangambalanga.md` | `d3ba6249c14ffb436548ccc38ddbba5ee844392e603764047026042709588449` |
| `Worlds/Astodan/Places/Terry's Tabernacle.md` | `e94e2f652e9d041d994d626abfa49a3c8bbcba278629f3f37994e2677c91e456` |
| `Worlds/Astodan/Places/The Hellton.md` | `2750d9b6dffb9fafd9a706bc1d8521389da9431fd44d5f000defa1072cf17965` |
| `Worlds/Astodan/Places/The Pit.md` | `78b530536c9f4c016eec3a9a0b9be760b83ce71389e82ef8857100054d64c524` |
| `Worlds/Astodan/Places/Tower of Icarus.md` | `766c7b625047886ba2ca763074263f81e4671eea2d3ff3637871287c5c67308f` |
| `Worlds/Astodan/Places/Tree of Life.md` | `26a13ee9e4197636da8e2d88846a8402c21abe033a8f63b6f853e7b952532506` |
| `Worlds/Astodan/Places/Voluptuous Breasts.md` | `f8e51ecf7d458c0997fe1f45bdfefbc12449f813cae2df5dab5c0a1a26eb7711` |
| `Worlds/Astodan/Places/Weary's Keep.md` | `931e0fbbb868a3b47caca9d2460f49d13093054b4b110a8f5cc13498346bf363` |
| `Worlds/Astodan/Places/Western Border Gate.md` | `bc41a17d23b5992d1237a02684d624b0375f414f7837c6720055acc7346eb9b7` |
| `Worlds/Astodan/Places/Yomen's Rest.md` | `a3497ca2507ab9fa539e5d99628b342344e097e5e1d390f1b3eaefd50956078b` |
| `Worlds/Astodan/Places/Zorth's Emporium.md` | `3f260bafd34474b4d4fffc3ba6b4f546c49ca16af2801fda9d6d7fde0505102f` |

Manifest itself is included; self-hash intentionally omitted.
