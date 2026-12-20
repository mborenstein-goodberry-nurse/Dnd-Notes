# Stage 6 — Pass 1 Import Manifest

## Import instructions

1. Extract at the root of the local SOD-Migration vault preserving paths. This overlay is based on the uploaded Stage 6 Initial snapshot, following Stage 5 closeout. Do not import to Production.
2. Replace files only if they still match the baseline hashes below. If any file has been modified locally, reconcile rather than overwrite blindly. No deletions, renames or manual moves required.
3. Open [[Stage 6 - Pass 1 Review]] and follow the Live Review checklist. Verify local Git checkpoint after acceptance. Await approval before Pass 2.

## Exact overlay inventory

31 existing quest notes, three existing review/progress notes and three new documentation notes (including this manifest): **37 Markdown files**.

| Action | Relative path | Baseline SHA-256 | Overlay SHA-256 |
| --- | --- | --- | --- |
| Replace | `Campaigns/Sands of Desolation/Quest Board/Collect the Mechanical Wonders' Enchantments.md` | 8444ad34c3d26dcf97d3637265c50d0489156ad4b5a0da561d55fb9c478d687f | 0045e074fb4133772c71012849714196f998a79dce6d8eb4a6aba2efc2f3c17b |
| Replace | `Campaigns/Sands of Desolation/Quest Board/Defeat the Hell Pit.md` | 033ef24432e04ef382eb51378acade31cdc37e97c28bf896b25dfc919703dc86 | 5ac429c12ee1388efefc7bc1f26b73c38dfae592cbeaa6e779ecc6774b0ac923 |
| Replace | `Campaigns/Sands of Desolation/Quest Board/Defeat the Necropolis.md` | 28aba76984e78347cd560bfbf692c7ca3b69e4b9e3085c8977bb48aebb11addf | 4553c97aeb86fb1deaca879759c30c71f2d74f5dd26e18952e87bcaf4b2e352e |
| Replace | `Campaigns/Sands of Desolation/Quest Board/Deliver the Hemispheres to Queen Isabel.md` | abd9104a1e15c85b6d09e3243d9e719130e22a66d6ca878c7590942b70410410 | 732691d8ceec1cf5b02882ddca146300cf142cf8bcbc400393f64cd92bee650f |
| Replace | `Campaigns/Sands of Desolation/Quest Board/Destroy the Spires.md` | 58345585d8323eeaefdfd66f8f4188f4cec44a1611c395d46cb939dabf283c1b | 03fa921c511d577db168609d0cd233ad504136637d84e3b5044eb54dd4da93de |
| Replace | `Campaigns/Sands of Desolation/Quest Board/Develop a Necrotic Weapon Module.md` | d5ebb9047be375db1be35532563543ae6d881355252edad317f7067cebf45d11 | 468191d5369a38fb4a804169a075ad8ef83846567efa75899490d82cc1e6c121 |
| Replace | `Campaigns/Sands of Desolation/Quest Board/Escape from Ingrail.md` | 0d235ec9adc3ef9319652c1e765a49438902c7475961d7345e23b3017326c5d0 | 861731477359eea9d73efc5dde3b6eac0348ce16aa4cc2c55db5eeff9b4c7877 |
| Replace | `Campaigns/Sands of Desolation/Quest Board/Find Weary's Family.md` | 0d2e9d9de9ba9dbab6ab73250fb0c8abc108f4e20a0d4fdeaec76ea6e1044d28 | 5571213d401f84ae7c6d008cd0a1c5c74721c78bcdcb62035bfba07c1ab229ac |
| Replace | `Campaigns/Sands of Desolation/Quest Board/Find Wynn's Home.md` | e43c71d92b07fc3bef958156f3a386dec505fdc2b4b5c2d7bf20e815ab34860b | 22386bf6256b6184fd3c981599254b591ab83d53ea40ede6898bbebff2d34635 |
| Replace | `Campaigns/Sands of Desolation/Quest Board/Find and Return Arthur.md` | a68e7c2d8700367856099d40b0e2def34296ce24f2e710eb442ba1f409b37eec | 7906b58f2ca0b6e9b7b41cd984614e231c1b683f3a495f40e738487cf9674674 |
| Replace | `Campaigns/Sands of Desolation/Quest Board/Find the Castle Ravenbrook.md` | 5c4be95783b432af1454763d1cd4b73210f0b6f5138e532aa4abb39916504085 | 5e250d22069026be3523766d564d45b55a518e437b6939d05891a1d563eb7ac7 |
| Replace | `Campaigns/Sands of Desolation/Quest Board/Find the Hidden Relic in the Caldera (2 of 2).md` | d56016768ea31892bdddb0258a25bee5ccd02b2bb93ce1253af102fd2c6b891c | 5cad3b34f99a428ca1596232df368f18f35f4d5e930ab0d817c5fda85e4fc6c1 |
| Replace | `Campaigns/Sands of Desolation/Quest Board/Find the Hidden Relic in the Towers (1 of 2).md` | a07744a4090a2907c558ff7a3852a3f9530ca6fb61e1e35ee8456ab1a3474416 | cbb147499ababc5a725848afe34331f4b1a6f0108ed0e34b54454fdb127d71b6 |
| Replace | `Campaigns/Sands of Desolation/Quest Board/Free the Raven Queen.md` | 3bed2c1b93edda16c8864f2d13cc404432d760810f98da7832b650194ced843e | effccd4ec1d6eede5c3a4fe7c41e8a3481e745663cb3eb54d3e8e75fcc1b736f |
| Replace | `Campaigns/Sands of Desolation/Quest Board/Free the Souls in Phoebe’s Gems.md` | 6269574119b2945e16c09b100a716b94ed6b5fa4ac444a00bd849df40757bbe3 | 2910cd774813dbe9d43cfffbb3bdda5704ffb6a7b8138a6eb01245a91f5f4743 |
| Replace | `Campaigns/Sands of Desolation/Quest Board/Oppose the Undead in the Material Plane.md` | 31f3b9c3b329314829b0a83a886fcead72cc43265d3567d4f8c47b34f8ec2767 | 434f857a8fe2a2be0575d70cb0933b24e53fe94a0d391c275d9f1ff8577f16d4 |
| Replace | `Campaigns/Sands of Desolation/Quest Board/Reclaim Weary's Keep.md` | 959c81bd90953eafecd428898e2cda4f3641cbf0868948d1245ca2cd1acd0dd7 | f554ab65bfddc19632ccee6b8d19d6c67eed24641e95230ec4ae9de3918da81a |
| Replace | `Campaigns/Sands of Desolation/Quest Board/Recover or Destroy the Orb.md` | e1e3ed16798727505cc63ce1f3c329f8043174cad977488f45a71b94e0f3fff4 | cc1efed6cef26e31ec43a6101cf18ffac24fc46dbc6007bd83170af350d693ac |
| Replace | `Campaigns/Sands of Desolation/Quest Board/Recover the Mechanical Wonders' Stolen Equipment.md` | 8477d5df862136377b09368c9e8f09404f2f1d3527c5020fa43b647d8899d410 | b80a4c6be3584c8c9bf5aeeb2249633d8486cc068567606995bdc1d51532915c |
| Replace | `Campaigns/Sands of Desolation/Quest Board/Restore Gork.md` | da7b78454b6eedc541cf4b7c588e251a421a543a7832e2b92efe2f5c07a9d9f6 | 971dcc9ae57e4eb1d82e6a4684bd0f48449a4db38359405074d369d65e251d68 |
| Replace | `Campaigns/Sands of Desolation/Quest Board/Restore Isabelle's Soul.md` | d54bd7468f17afe1ce5ca78c21ad146097305b1b901c86691eccafa655d049d8 | 30ec01777c83c9bcc35648504b96dd48f98d57c41966cf9ca1ab558d50c1547b |
| Replace | `Campaigns/Sands of Desolation/Quest Board/Restore Waffles' Form.md` | 210933cedd812a133d5fdcae0a26930b77c3ed2c8b2079ddac465a8604bd8f47 | 53a8c643d7327fceb96cd31b9b71fb486d90fbe71495e1c720cd4fa98404826a |
| Replace | `Campaigns/Sands of Desolation/Quest Board/Return Queen Isabel.md` | 24bfedb47aecabe4cc600e27bcff0e481d44a334c05b3ededdbac5a24ca6b58b | fe5a3caaa3fb060da123e11feb8253d05c4e2cc3986769db161557b607275d8d |
| Replace | `Campaigns/Sands of Desolation/Quest Board/Reunite Thornwick with His Son.md` | 43af243a327c8afc5d511ebfce467b4982b8291c82bddee3137ad0e409eb2bc8 | 046dfda7ca54a6a543b497bcb0392410e473f305792e0cd500fa868562eef268 |
| Replace | `Campaigns/Sands of Desolation/Quest Board/Reunite the Kingdom of Sirvana.md` | 25c1e0102bc2f8b7b205db311ca469dd5068b4c6daea6eebd1fb1f4f0d5fe1c9 | f9faf0e2d6d55984813b0b76149e9fc0074c1de6ddd654122b6f76e8e36cc9da |
| Replace | `Campaigns/Sands of Desolation/Quest Board/Sands of Desolation Setup Quest.md` | 05af17f95b7a91164611601898f29f492d76bce4a24780b90b2b769823ac46fb | b95fe86ce145909f70b83d84e5aa3e15f08bb59e0350fbc77d137c996300d7b5 |
| Replace | `Campaigns/Sands of Desolation/Quest Board/Save Astofen.md` | ac6b9d77aea7c671af5b5711dd17fd4538f84d514698c05572813597fa179725 | bbfc8eaddf96466390dbd852508b57f56f1bef857b19022e07018fae680d9052 |
| Replace | `Campaigns/Sands of Desolation/Quest Board/Secure and Free the Core.md` | c655c302d4e7522d16e4da9c1d7fc55d888f16d6e77cfc9fe471b645484ecadb | 19e5c756dffb78b2e07d02edfc32f8b8967e9ac544a9f5623a4340d83c58d790 |
| Replace | `Campaigns/Sands of Desolation/Quest Board/Sever the Planar Connection.md` | 4b42368c05009aed7e9ad4f789e5eda5cc46491821eda1e84ffc917c88116122 | 1266812b2fb031d64e37845db7dc487f6350f0d81a6a394113f931e87b7af5d0 |
| Replace | `Campaigns/Sands of Desolation/Quest Board/Survive and Defeat Biara.md` | b1cd963e869088b0f37ce85f8da0da92a23f0307a5a3806178c5c2701cffed31 | 282ecbb6cb7e3e02c039b50e8f23e9dbd65bd5a9b4000af923f75d66011433dc |
| Replace | `Campaigns/Sands of Desolation/Quest Board/Unite the Griffin Empire.md` | ee80b94cc05864c015cc59cb323f841e7e39adaaee47c23bb16720951ebc2c20 | 591d77a44bfd2aa142a1f676696b2f177b5a0363a9a81c92fbb8e3ddeac29bae |
| Replace | `Grand Campaign Review - Progress Report.md` | cb6429276b0dea7c49da5a3c30dddc030a7f3d5510d9f5a134c9edd395e5fa36 | 97c4cf69732927aee61bb9d60ce59de56b39f52b28db4a382a1015990a8c22ab |
| Replace (append only) | `Reconstruction/Sands of Desolation/Grand Campaign Review/Master Review Register.md` | 671fa6089f292c5dcbe11b6a7cb1ff1f409f904afa0bd4dd45fb6109224b520d | e7833ac25c0f8781b248c62989af6edeb4cc00bd5eba8960fd2a5589634ed574 |
| Add | `Reconstruction/Sands of Desolation/Grand Campaign Review/Quest Continuity Register.md` | — | 3bb4a65514f56f311f06da98ec7e6406d9e9c77a84103e3cd23f5fb5d547ac9e |
| Replace (append only) | `Reconstruction/Sands of Desolation/Grand Campaign Review/Review Standards and Scope.md` | 52d42d427e9853fef981717c934bcbabca487ece81570919570a92a87952c21b | 46563a2edf9dbd87a1a0fc29977c7b4452061e16fce1efef057b8db6c2204447 |
| Add | `Reconstruction/Sands of Desolation/Grand Campaign Review/Stage 6 - Pass 1 Review.md` | — | aa147a4cd35d18b88666aae9c4e46b66b4bdaf79d7ba7a4c1fdff94bf0f84eab |
| Add | `Reconstruction/Sands of Desolation/Grand Campaign Review/Stage 6 - Pass 1 Import Manifest.md` | — | Self-reference omitted |

## Static QA

- 31 unique nonnegative quest numbers 0–30, 31 unique note paths, 15 Completed / 16 Active in baseline and overlay.
- All 31 Quest notes still parse as YAML; exact expected metadata delta only: aliases (30 initialized empty, existing Q028 alias retained), Q000 subtype/priority, 24 invalid date placeholders removed, narrative gameDate Not set. All other metadata intact. No existing note creation date or calendar name changed.
- All bodies beginning at Overview are byte-identical to baseline. All 31 notes have exactly one aliases control; all 23 assigned notes now have exactly one Party display. Existing status toggle unchanged. Existing Q000 historical checklist preserved.
- Narrative mission types and priorities unchanged. New Q000 setup values supported in its own controls. Main Quest simulation unchanged: Q013 from priority and questNum sorting. Quest Board and homepage unmodified.
- Previous Master Review Register and Review Standards and Scope bytes preserved, with new approved sections appended; progress report checkpoint refreshed. All old records retained. No source, journal, character, item, place, mystery, template, other campaign, shared-rule or dashboard edits.
- Owner-side Meta Bind, Dataview, Calendarium and Git validation remain pending. No local merge or commit performed.
