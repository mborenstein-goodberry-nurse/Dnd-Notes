# Stage 6 — Pass 2 Live Review: Quest Giver Display Fix

Owner requested a cleaner empty Quest Giver display after reviewing Stage 6 Pass 2. Present an em dash for no assigned giver (including empty lists and null) rather than an empty-list rendering. Preserve the original linked giver and all frontmatter when present.

Import into **SOD-Migration** after the Pass 2 overlay. The 31 quest notes have exactly one inline Dataview expression changed each. No metadata, assignments, outcomes or body content otherwise changed. Do not overwrite local changes if a baseline diverges. No deletes or renames. Shared Quest template remains unchanged for this campaign-local fix; carry its display parity into planned technical QA or a separately authorized template patch.

Live Review: open Unite the Griffin Empire (empty list), Develop a Necrotic Weapon Module (empty list), Restore Waffles' Form (null), and a known giver such as Destroy the Spires (Chalar-Nali). Expect em dash for the first three, clickable link for the last. Owner-side Dataview rendering still needs verification; static checks ensure every note is otherwise byte-identical and YAML is unchanged. After verifying, commit locally and close Pass 2.

| Relative path | Baseline SHA-256 | Overlay SHA-256 |
| --- | --- | --- |
| `Campaigns/Sands of Desolation/Quest Board/Collect the Mechanical Wonders' Enchantments.md` | 498a3fc8586bc9c62a60e2b113494e8fbfe9e6af5d12626a42bcc6871552dead | 3d4908fb39cea21fd4ca967683f2d2fc4b51085c58be76e3332f32a84b1edf1e |
| `Campaigns/Sands of Desolation/Quest Board/Defeat the Hell Pit.md` | 5ac429c12ee1388efefc7bc1f26b73c38dfae592cbeaa6e779ecc6774b0ac923 | 57a2aa81b7df57df6570ba2e3586ce9e41889aa08821b01ea8f076f9c17ed340 |
| `Campaigns/Sands of Desolation/Quest Board/Defeat the Necropolis.md` | 4553c97aeb86fb1deaca879759c30c71f2d74f5dd26e18952e87bcaf4b2e352e | 96f18763ef12b4e429b4961782367572be91f2d74988d10943cb0699b8f09bf8 |
| `Campaigns/Sands of Desolation/Quest Board/Deliver the Hemispheres to Queen Isabel.md` | 732691d8ceec1cf5b02882ddca146300cf142cf8bcbc400393f64cd92bee650f | 911de23679f1832c3f6d15c109f43f1cc5b3a1b38904ee4d87745cd3dcc4f13b |
| `Campaigns/Sands of Desolation/Quest Board/Destroy the Spires.md` | 03fa921c511d577db168609d0cd233ad504136637d84e3b5044eb54dd4da93de | fc21cda27058089e8f7520eaebf2d16283635f834b9c36edfe28b41a3ce40ec9 |
| `Campaigns/Sands of Desolation/Quest Board/Develop a Necrotic Weapon Module.md` | 468191d5369a38fb4a804169a075ad8ef83846567efa75899490d82cc1e6c121 | cb5aec5dd0d17f2097936c1718271fb9d71a2475a0f6e0daaade393210fb2477 |
| `Campaigns/Sands of Desolation/Quest Board/Escape from Ingrail.md` | 5c536a2f3126c20ed5a740fddf50212413945c65f0b56bfce39d42a71cb4645b | 70b975f36e13685bed7fe52f5f6d1e9c16e5accf5912174ca3414902f6f38b5e |
| `Campaigns/Sands of Desolation/Quest Board/Find Weary's Family.md` | 28261db1f7dc6e2e0b30befd30e40166cab37da33ef902f35c256ead461e486d | ff712b5adcec97b15342c580e856d086ca17e8814830dd61b797b9d88f79c757 |
| `Campaigns/Sands of Desolation/Quest Board/Find Wynn's Home.md` | db74ca5d0d23356f250cddf90461dc858a7ce11b013cb7977bbd439b67453f08 | 7477784e58152c56d91c20bebf6a9e09a3d408df0c4148b5983eac1d8807ecdd |
| `Campaigns/Sands of Desolation/Quest Board/Find and Return Arthur.md` | 7906b58f2ca0b6e9b7b41cd984614e231c1b683f3a495f40e738487cf9674674 | 7f5ddf7dd8db4117b0205345bfb867b58f881bab6dae5e296fd99c6d49ef8128 |
| `Campaigns/Sands of Desolation/Quest Board/Find the Castle Ravenbrook.md` | aec38856768200dd07b08c8761f9f4957500d699f54665398fb6918303f2a7ef | 673f4514704004b8e182e47b4a7711906d36bd02bc80a92d4cf43df17b1e0d26 |
| `Campaigns/Sands of Desolation/Quest Board/Find the Hidden Relic in the Caldera (2 of 2).md` | 544d7f471fc9769dead76c6d0a1989a76422e5eab3c60b95a153746f3b77aba3 | 738fa9f126bb75851ea4002544ce6e8a907a46a2abfce77a72864758eaa19589 |
| `Campaigns/Sands of Desolation/Quest Board/Find the Hidden Relic in the Towers (1 of 2).md` | 25a376410595a13e1ef2e7406dea647ae23121ec9f51899368671f3d005175de | 238f093b961e6f5232ec32fe00e003b0e3049e8cae21c24fb98ae9a5e18b8b41 |
| `Campaigns/Sands of Desolation/Quest Board/Free the Raven Queen.md` | effccd4ec1d6eede5c3a4fe7c41e8a3481e745663cb3eb54d3e8e75fcc1b736f | 881eac1e637f18a2c17eee41bd016bbe2edfc05933119fa9a0470b90eb93bea5 |
| `Campaigns/Sands of Desolation/Quest Board/Free the Souls in Phoebe’s Gems.md` | 2910cd774813dbe9d43cfffbb3bdda5704ffb6a7b8138a6eb01245a91f5f4743 | 809c948f9839418bcfc72e142b010a324c5a96b6056d573e95deab7a44906e6d |
| `Campaigns/Sands of Desolation/Quest Board/Oppose the Undead in the Material Plane.md` | 434f857a8fe2a2be0575d70cb0933b24e53fe94a0d391c275d9f1ff8577f16d4 | 2692da3b5c94a64a555c4897ad68517ff38ba3c479aac4db65123222dfd0d304 |
| `Campaigns/Sands of Desolation/Quest Board/Reclaim Weary's Keep.md` | 31f0f1f09c60ef1b3bb046e0caa7bb6e9ee76a05b492f0195e8f354b2b75990c | 42cc9523b5e7745e94d428a59309397c4ac41d53444e3b4738f1954d1f96b24e |
| `Campaigns/Sands of Desolation/Quest Board/Recover or Destroy the Orb.md` | cc1efed6cef26e31ec43a6101cf18ffac24fc46dbc6007bd83170af350d693ac | 48f7c554e8f823165a260dfbd2974300a0881ee7eef94f2701155588df9e9ae2 |
| `Campaigns/Sands of Desolation/Quest Board/Recover the Mechanical Wonders' Stolen Equipment.md` | e25eae92b254b383de3a342260f73f981e8aa43d727e7e124a4af43a80b0ba4b | eaa7f3e988dd4b824ffad17b85eed7f1b72f9ae110e24872eb9177e6dc6ac37f |
| `Campaigns/Sands of Desolation/Quest Board/Restore Gork.md` | 971dcc9ae57e4eb1d82e6a4684bd0f48449a4db38359405074d369d65e251d68 | df847685ea3978f2e39ea997e18cd6e586ec671b09f6d467154e86969b7c66ed |
| `Campaigns/Sands of Desolation/Quest Board/Restore Isabelle's Soul.md` | 30ec01777c83c9bcc35648504b96dd48f98d57c41966cf9ca1ab558d50c1547b | 2b2e35fd3baa8128b1f6d490b415a9ee28b1cae9ca3bb8525d697fab9b47fde3 |
| `Campaigns/Sands of Desolation/Quest Board/Restore Waffles' Form.md` | 53a8c643d7327fceb96cd31b9b71fb486d90fbe71495e1c720cd4fa98404826a | 5f53fb1c265eb3600f61e0fa60fda226c9a658460e5d4befea9af59ec1500e7c |
| `Campaigns/Sands of Desolation/Quest Board/Return Queen Isabel.md` | fabee2f7cfc41dfbdba66909b853d797fde5522ac3a351fc817457539e604c37 | c7fbd9d23b007da89b59a710eb5e34fc99d07687a70306476a54367714986057 |
| `Campaigns/Sands of Desolation/Quest Board/Reunite Thornwick with His Son.md` | 046dfda7ca54a6a543b497bcb0392410e473f305792e0cd500fa868562eef268 | c91b9826ff77b029108f4f0f1b2658387b68984d5c9122d99412b2a65bfa449c |
| `Campaigns/Sands of Desolation/Quest Board/Reunite the Kingdom of Sirvana.md` | f9faf0e2d6d55984813b0b76149e9fc0074c1de6ddd654122b6f76e8e36cc9da | 6532f7c986bd194244d958b35ebd86ba27e9808b1928656beff7a8fcdf613781 |
| `Campaigns/Sands of Desolation/Quest Board/Sands of Desolation Setup Quest.md` | b95fe86ce145909f70b83d84e5aa3e15f08bb59e0350fbc77d137c996300d7b5 | 5a0b37de9fae72f4d95ee6068333a4114ca627d6af2d4a19ddfc6d42228e4121 |
| `Campaigns/Sands of Desolation/Quest Board/Save Astofen.md` | bbfc8eaddf96466390dbd852508b57f56f1bef857b19022e07018fae680d9052 | 7be66739d93fabfaebea2db4732b11c286e188db542c2f030b9b94cce6b70090 |
| `Campaigns/Sands of Desolation/Quest Board/Secure and Free the Core.md` | d1c0c704ad8869554aded147b79ae498538c7e9870c28377bcbf7082e49fadb2 | 0c7bb3128ac9ee3de63706c55f6426ac2bb8f0b0d0e35f12ecd2d03d97fd89af |
| `Campaigns/Sands of Desolation/Quest Board/Sever the Planar Connection.md` | 1266812b2fb031d64e37845db7dc487f6350f0d81a6a394113f931e87b7af5d0 | 1c13d3a2c7b768536d9b3842c46d08df8b811fe67c3fa95a1823d1fc26d57b49 |
| `Campaigns/Sands of Desolation/Quest Board/Survive and Defeat Biara.md` | 3389a4ff308063b6ef9dfe86d4ddd9fb218a90a25bffc4a314dac658afe73afc | c3f154eba5dda9235f5c0009238a52681ab6ffda3934faee2ea2c997feb9fe70 |
| `Campaigns/Sands of Desolation/Quest Board/Unite the Griffin Empire.md` | d4fb45ef39cd42e39e084a7b43835173d1911ee52eb7dde2f84e03e2488ed24d | b2fc1a8ce20e8b8bdafdcbc5c782a2754f9d5ee3f72a4d959bb3d46dbaa56684 |
