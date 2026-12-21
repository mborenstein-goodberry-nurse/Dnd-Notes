# Stage 6 — Universal Mission Type Standard Import Manifest

Extract into **SOD-Migration** after Pass 3 and earlier Quest Giver overlays. Compare baseline hashes before overwrite; the owner tested a selector locally and may have divergent changes. A local change consisting solely of the approved selector is compatible; preserve any additional substantive local edits. Do not overwrite such edits blindly. No deletion, rename or move. This is a universal standards patch (not final Pass 4 closeout).

## Exact inventory

49 Markdown files: 39 existing quest notes (35 regular selectors and four setup notes), shared Quest template, two shared documentation files, five existing review/progress records, and two new review/manifest records. All 41 campaign quest notes inventoried; two setup notes already compliant. Setup template unchanged. No other campaign narrative subtype change.

| Action | Relative path | Baseline SHA-256 | Overlay SHA-256 |
| --- | --- | --- | --- |
| Replace | `Campaigns/Adamarte and Adventurers/Quest Board/Adamarte and Adventurers Setup Quest.md` | 98cfc288a1115cdcda25ccea510eac24e2923aa30d06970d98d5617c8a3e2af0 | 737d3e014c64d72b97a58782e8b78be3e8e5014ef19cf63c379d27c61d937951 |
| Replace | `Campaigns/Bullets and Broncos/Quest Board/Learn Blacksmith's Tools.md` | 3cbd1314f1c0d7ada1b5a1ba0be75c10eba82ee0b853bcf80d5549949ec2d58e | 699f6055576166021820a94cc314edcb9a4737666aa6791d3ffd103a1588e026 |
| Replace | `Campaigns/Bullets and Broncos/Quest Board/Upgrade Ankheg.md` | cc073fe6999da4c5dc50aea587b0f2393d31944fdaba27c44d8c416f98c4a999 | 9e4e4c74cb29e28b7e4d866e14ae561407af09284a993d7b534853c58da1469a |
| Replace | `Campaigns/Sands of Desolation/Quest Board/Collect the Mechanical Wonders' Enchantments.md` | 3d4908fb39cea21fd4ca967683f2d2fc4b51085c58be76e3332f32a84b1edf1e | 1b3ff48bc2c06d3ea83a9a28d7851a68a69cca35aa8e888891f0e90f55259585 |
| Replace | `Campaigns/Sands of Desolation/Quest Board/Defeat the Hell Pit.md` | 8fb8dcae884830ee28f82b509704573b3423012500ec756ac3e968b96ddd57cd | f24f7246f064d713828c5ef7fb176f0ec566071717398aa93c5adb6410abd9c9 |
| Replace | `Campaigns/Sands of Desolation/Quest Board/Defeat the Necropolis.md` | acabc4d2d7615a5ec88e4539c585e2c6c35a531979113ba08ac197b80a68c3fa | f1970838c2562eaa11e55a14ade3b28b96c8a97a8c566ea1da172ec348cfcc18 |
| Replace | `Campaigns/Sands of Desolation/Quest Board/Deliver the Hemispheres to Queen Isabel.md` | 981678cbf16a9504de6f2fc8a4a91eefe41e23e0a62542d3d12f8800eeb55f77 | b502d0c3a29fb3175240c77d6ec0d75ac11391101fabc5232686417ffcfb7ac0 |
| Replace | `Campaigns/Sands of Desolation/Quest Board/Destroy the Spires.md` | fc21cda27058089e8f7520eaebf2d16283635f834b9c36edfe28b41a3ce40ec9 | 747b7bb7054e5d568256e84e06c44cf8617003ba6a949a4be96ba6633afe691d |
| Replace | `Campaigns/Sands of Desolation/Quest Board/Develop a Necrotic Weapon Module.md` | 75733d75fa1ae7ca42ab264692ea7cf4ff98d3b7a001841af0f26843f23ed64e | dd264dfe06611493b7643623c779471db7715465ef7587060d714860012303c5 |
| Replace | `Campaigns/Sands of Desolation/Quest Board/Escape from Ingrail.md` | 70b975f36e13685bed7fe52f5f6d1e9c16e5accf5912174ca3414902f6f38b5e | fcb1c09fe804fd1a2121874656fc6a4d2ffd88eaf4237142c30209a6b8da1d45 |
| Replace | `Campaigns/Sands of Desolation/Quest Board/Find Weary's Family.md` | ff712b5adcec97b15342c580e856d086ca17e8814830dd61b797b9d88f79c757 | 6eef41bd251862234ab6f5ba759899902185626998578b151ed05a247b42ec78 |
| Replace | `Campaigns/Sands of Desolation/Quest Board/Find Wynn's Home.md` | 7477784e58152c56d91c20bebf6a9e09a3d408df0c4148b5983eac1d8807ecdd | bd2279497ed38fdd2bdd7983f59c17b8b8640356892e39498746ea7185a74459 |
| Replace | `Campaigns/Sands of Desolation/Quest Board/Find and Return Arthur.md` | 2d156f947b2d3cf38d45dc06a4133b4aa87e1865e9aa3fcd358a76fe315f21e9 | 57972e349f86ab86c75dd5946678e484489d51f105c12e5caf40d22043e50f88 |
| Replace | `Campaigns/Sands of Desolation/Quest Board/Find the Castle Ravenbrook.md` | 673f4514704004b8e182e47b4a7711906d36bd02bc80a92d4cf43df17b1e0d26 | 60c673d112673ac9dce01859081f1fa896164eeb7286084f3ea912109abfbcb6 |
| Replace | `Campaigns/Sands of Desolation/Quest Board/Find the Hidden Relic in the Caldera (2 of 2).md` | 738fa9f126bb75851ea4002544ce6e8a907a46a2abfce77a72864758eaa19589 | 6d3ede7b9fc5305ef29b9acd1aa36066b138f74ec207e84a5bff8799c1c2ed19 |
| Replace | `Campaigns/Sands of Desolation/Quest Board/Find the Hidden Relic in the Towers (1 of 2).md` | 238f093b961e6f5232ec32fe00e003b0e3049e8cae21c24fb98ae9a5e18b8b41 | 249f4e0375b8348447e832aec0fd49850ff56442abb33261a5f69e21ef7830e3 |
| Replace | `Campaigns/Sands of Desolation/Quest Board/Free the Raven Queen.md` | 02cf0c30feff52fd1335bf9f352b3e4a8ba044c4ad475293b611bc1930e9f997 | c64694d40eaf94ad38a781dadcb3d0ca957eb96dfe610198420d114535ba9906 |
| Replace | `Campaigns/Sands of Desolation/Quest Board/Free the Souls in Phoebe’s Gems.md` | 8d7134701e3af2c491df51c5835fde3aa8d47525fa15e46efe3030b26874abd3 | f7a5a1c96c326c0207ea84c14149aa288c9f86ac17b35c2e47e46a2180ac1ec8 |
| Replace | `Campaigns/Sands of Desolation/Quest Board/Oppose the Undead in the Material Plane.md` | 6b6b6f09e32bf898e7fcd93878dafc5da5d29e221b18b99bc33ded013b26bac6 | cb806f964b9321da724a361732778e836b5133193b5a743425d0c1b38ab6e11a |
| Replace | `Campaigns/Sands of Desolation/Quest Board/Reclaim Weary's Keep.md` | 42cc9523b5e7745e94d428a59309397c4ac41d53444e3b4738f1954d1f96b24e | c77caaf942c58206da45322c4c1cf09edb82fcb9932ef938a4c3dd72f8e8ffab |
| Replace | `Campaigns/Sands of Desolation/Quest Board/Recover or Destroy the Orb.md` | ff26e0860403f96d9c00948f76634553291a725d40b7ae2c75e38d383f620792 | 59a12a5a3d364c95ea1a590efb16a1f51ef726e51a567e422c60f4996cb7b1fe |
| Replace | `Campaigns/Sands of Desolation/Quest Board/Recover the Mechanical Wonders' Stolen Equipment.md` | eaa7f3e988dd4b824ffad17b85eed7f1b72f9ae110e24872eb9177e6dc6ac37f | 50fd66915d931afc196296117f25f8ad16e10d981790573d33b710805b3c9119 |
| Replace | `Campaigns/Sands of Desolation/Quest Board/Restore Gork.md` | 390bf9ea5ff6e10fe9236a4fb7632b442261439007cc679b2d53b0ce78bf45dd | 2b98aa93668d8f37ccf19d9f110bafa79a8c42dba2a8a2ca1e249a430b424a40 |
| Replace | `Campaigns/Sands of Desolation/Quest Board/Restore Isabelle's Soul.md` | c89c6717473a50128e908a5f7445f4a8c63eafe53e9cee643d9910853efb653a | 3490512f48576cc225c7250118dcb09c0675c1ed07468b70db4e0bba27c285ee |
| Replace | `Campaigns/Sands of Desolation/Quest Board/Restore Waffles' Form.md` | 9acebf44fdb9a007d873a955cb5832c05ab31888fea0278167eb0c3f9f70a8a3 | 53222c8b475d7aa3ec6a293eb0d319d96477ae515c0f846f2edac9ab00f18b7e |
| Replace | `Campaigns/Sands of Desolation/Quest Board/Restore Weary's Soul.md` | c94d2fced0f12032e5250d9d2dd5dd39dab0173b6bf4b125c1df1c8416705dae | 745c8ef06a7f1a3849ed9907a6e986fdb782a1cb542c876bc1b35fd7794e44f7 |
| Replace | `Campaigns/Sands of Desolation/Quest Board/Return Queen Isabel.md` | c7fbd9d23b007da89b59a710eb5e34fc99d07687a70306476a54367714986057 | 3b514ed176ea52c88c97d4a42d1640569b226f6bac0d588a06620c235a72dff8 |
| Replace | `Campaigns/Sands of Desolation/Quest Board/Reunite Thornwick with His Son.md` | 7cd424f67b4b8aa4993c25d367e2e704ec1ff28dc8b738c3df206b1d4db70a09 | 72725549083652d382aab25676bf5c18aa50f8cc6cb3a59d39570337958a6ce0 |
| Replace | `Campaigns/Sands of Desolation/Quest Board/Reunite the Kingdom of Sirvana.md` | 69a9f9ce16d48c47c40ee19a732c0b77dc7fc08fae3b8279e69f025001c3af6c | 62a0514b4de73baa9cf948ecdf9c7dbc7528534453a699975074530432454e6b |
| Replace | `Campaigns/Sands of Desolation/Quest Board/Sands of Desolation Setup Quest.md` | 5a0b37de9fae72f4d95ee6068333a4114ca627d6af2d4a19ddfc6d42228e4121 | a56f58d728d99c87fa1c3eabcc190d46691499234bf8b8f3f142ee6e614276ab |
| Replace | `Campaigns/Sands of Desolation/Quest Board/Save Astofen.md` | fba4aaac9d0188c16a7733af2b57f6f4df132dee59bb3fe6efcab2aaeceebb63 | 8fd36704b73d673923461f3aa7a5478c648a87565dd665b42d5830787cd003f1 |
| Replace | `Campaigns/Sands of Desolation/Quest Board/Secure and Free the Core.md` | 0c7bb3128ac9ee3de63706c55f6426ac2bb8f0b0d0e35f12ecd2d03d97fd89af | 01a189c85f4258823fe42c3331863f750a0b56ac068d22e89fe697d675482365 |
| Replace | `Campaigns/Sands of Desolation/Quest Board/Sever the Planar Connection.md` | 91d694f5ca678e369ea7e776b34419ab9dde35fe81c5b66015a2b24283dcbcbf | 0f958fbe971c1a818efc93e8d6823181af536f8b26e595f401729acefbc3b1f1 |
| Replace | `Campaigns/Sands of Desolation/Quest Board/Survive and Defeat Biara.md` | c3f154eba5dda9235f5c0009238a52681ab6ffda3934faee2ea2c997feb9fe70 | f71ad00e90e35c40ff712ce60108932b046b208438570c6ba998170d822f51d5 |
| Replace | `Campaigns/Sands of Desolation/Quest Board/Unite the Griffin Empire.md` | b2fc1a8ce20e8b8bdafdcbc5c782a2754f9d5ee3f72a4d959bb3d46dbaa56684 | f8363296a73b03514a09a4709ec45f69415bfefe37b33ce461e4af18f212bd77 |
| Replace | `Campaigns/The Monster Under Hollow Mountain/Quest Board/The Monster Under Hollow Mountain Setup Quest.md` | 7f131f8c0134a79476b81a475763fe50aaaafa9010b774743a6dac46a9acd56a | 13c4737f6f91b793963a67ebe2f79e6e8cad75ed2379ce8040fb51d9d2d99294 |
| Replace | `Campaigns/The Privy Privateers/Quest Board/The Privy Privateers Setup Quest.md` | ed8fec9c39729acf0cac40d048792042288ad08e28780120a2acfd1202f915a5 | f916b59e0d77fe95a1828997853a02bfafe4fa0d82c16a353f8f5ad52ee7d439 |
| Replace | `Campaigns/What Lies Beneath/Quest Board/Finding Shayann.md` | d32b2081197593d20dbb5a7375b58013aceabe072faf89370eb46e29da331f95 | f34d2bc0d6d9731798cdd3a5e5bb3e852c17f8878c90dd5a48ee51cba68e9e55 |
| Replace | `Campaigns/What Lies Beneath/Quest Board/The Stolen Artifact.md` | 076f04e4269a5f12acf33199def69d8df936f48b99208bb5ca8db36d95971434 | b62c57ebdadc739147dccc5b6fa84d5187530b2de2e1e4893db58a11ca6c5b58 |
| Replace | `Grand Campaign Review - Progress Report.md` | 0112d668395353571d0d4bdc397943c954b778f13372b8f2269e8c2f6d455adb | 82b8a7d3868d2080f2268396045b2694d26d52b53db811259cfa2760a09a9b1d |
| Replace (append only) | `Reconstruction/Sands of Desolation/Grand Campaign Review/Master Review Register.md` | 3b4ea036cdee1e282356e1bc63462f96952b45d702ce8bdf10122b8d2e051ce7 | 8700d0e8bc8182bc1fbb907e221a718aec3bf7847238fec303fa7bb5c83d4bf0 |
| Replace | `Reconstruction/Sands of Desolation/Grand Campaign Review/Quest Continuity Register.md` | 138d5bd8209841fe936bdfb44159da9f1c926fa7e80c59d5e9f89eebfc51269f | 21120812646410e953837000abb7666a60929e271a2d1021957fb9ffdbe700ea |
| Replace (append only) | `Reconstruction/Sands of Desolation/Grand Campaign Review/Review Standards and Scope.md` | 4e330469ee37ec5dd25a8adf8de08156d03ba5d642af997b074e608cf8a81424 | 5b8b9f00f95282a8525cf51143c24b6b7225d21fa8ee13107916a7455e785a9b |
| Add | `Reconstruction/Sands of Desolation/Grand Campaign Review/Stage 6 - Mission Type Standard Review.md` | — | b0f63d15ff6d670dc0a938483fe8eecb6ba15e58b13f53784221b8f094b7a5da |
| Replace (append only) | `Reconstruction/Sands of Desolation/Grand Campaign Review/Stage 6 - Pass 3 Review.md` | 2cd38c01ad0dbe180c78074054f036a0f5549573f34f3997fda1f03c3ed384d1 | 64b8ea9c796f2c83aae4a53fe7ec818cd6c75855608947f30cf5633d46c66941 |
| Replace | `z_Documentation/06 - Quests and Mysteries.md` | e0d4390d6f2ae652b20f3cc9b85cb6fefa47424e7f760725ee9fffe04a557b79 | 276390b20703f0aff1a31bd01b58d26b7f9322e3a7da8ea5301b98504db9b98e |
| Replace | `z_Documentation/90 - Reference/Metadata Reference.md` | 031e4ce63ea36c7477f228d6c11ff6a1193ef11d5609470f7a9cf698fcf3187c | 1447603670ba4c3209e83a91455eea6953202959fbbe503ed1aded5c9c931ece |
| Replace | `z_Templates/1. Story World Templates/Events/Quest.md` | dbecf0c8be833609276154a057fdb19c68103fa32c59877c83bd99762db1bcfd | 61a716672522a9d6050b6345b005554f610d076abfb7184cb2e3ff8a46b09ce6 |
| Add | `Reconstruction/Sands of Desolation/Grand Campaign Review/Stage 6 - Mission Type Standard Import Manifest.md` | — | Self-reference omitted |

## QA

- All 35 regular notes share exact 13-option order including Other last and no Setup; template matches exactly. Setup classification reserved for six actual setup records. Existing setup selectors are read-only, preserving their layout and progression; two legacy setup subtype corrections. Shared generated Setup Quest already correct.
- All 41 quest YAML records parsed. Every original field except approved subtype changes is identical; every body byte-equivalent after normalizing line endings and replacing ONLY the mission-type expression. No changes to original dates/statuses/priorities/party/assigned/questNum/evidence. Q013 Main Quest; 32 SOD records (16/16). 17 subtype changes match approval; Other 2.
- Docs agree with tested selector and definitions; review inventory reflects current values, historical review dispositions remain historical. No post-cutoff gameplay, other primary record, board macro, priority or giver edit.
- User tested one dropdown; remaining owner-side live verification, local Git checkpoint and final Pass 4 QA are pending.
