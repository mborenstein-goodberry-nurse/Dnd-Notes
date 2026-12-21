# Stage 7 — Pass 1 Import Manifest

Extract into the root of **SOD-Migration** using the supplied Stage 7 Initial snapshot as baseline. Compare baseline hashes before overwriting; preserve divergent local changes. No deletion, rename or move. Do not import into Production yet.

## Exact inventory

86 Markdown files: 80 existing SOD mystery notes, three existing review/progress notes, three new review/register/manifest notes. All other files unchanged.

| Action | Relative path | Baseline SHA-256 | Overlay SHA-256 |
| --- | --- | --- | --- |
| Replace | `Campaigns/Sands of Desolation/Mysteries/Collin Moore's Allegiance.md` | ed7d11526fd645d72d923e0de0dd2bc6710965d1da264e9ec8e86fc9aa6d3e91 | d693f3b38666e5ea9b13d75f3224d4d5247aaf95cbba5ed9354231253cb82c12 |
| Replace | `Campaigns/Sands of Desolation/Mysteries/Diane’s Altered Memories.md` | 14b7407fe91db3d7958a61eabd3a3115f43869ef2a5b6cbc1ae37cd08405750c | 0af243c7e8d2611327bc317297b4de28e91d2f345eea0cd17ac43039282ccd43 |
| Replace | `Campaigns/Sands of Desolation/Mysteries/Diane’s Biological Father.md` | 648642d13df3d1f8c61d9fd429d3745266e287acf5c6c0b395cae49df5ffb294 | be39773a953d34616c2b8246742409cbdbf5eb2224c219f5563862ae6f23e2eb |
| Replace | `Campaigns/Sands of Desolation/Mysteries/Draconian Intelligence Gathering.md` | 31e804ac5deebb280090bd59b4768b6cf2c8479337aa3c783b1aa626ae07f91d | 4fb7f6d4c28d754d40a86866138f5f5f55050b4ffafe8a111904d1445b9ad145 |
| Replace | `Campaigns/Sands of Desolation/Mysteries/Falatir's Concealed Coin.md` | e005a45fa14311a716c79f2f48d0c6731d52758b75998be677e9f5302f3e94bc | 4d29f5dcce129817311cf33f38cf3b4a0263a042975d56bc7944d160a01f00a3 |
| Replace | `Campaigns/Sands of Desolation/Mysteries/Falatir's Search.md` | 0bc9b6d67a855b436d63d8f74a8bf9b12b7f281a392a76f749c45e130d6f215f | 2ddfd611b28359faf77d94d31f54282b296d08df06a1b0ef3f39c710a23e645c |
| Replace | `Campaigns/Sands of Desolation/Mysteries/Gideon and the Sovereign's Alliance.md` | 4cff96af2b7d3bc5d0dce32af13e0d5faacfee01a3adde555678f58c0c9631f7 | 040d89f5733ef96149c6873842689b11b59c7bb8ebf862a7c59c56e15f85aac8 |
| Replace | `Campaigns/Sands of Desolation/Mysteries/Godric Griffith's Ascension.md` | 0932b6211c31fee9038a048311f93209e46bdd5b37cd78d6523668f1a4b81b2a | 96de66c62aaf3239de0de416bd1168c767b0dc76fb362baeae35196782909629 |
| Replace | `Campaigns/Sands of Desolation/Mysteries/Gork’s Soul.md` | de904ca42a7420cda8b8439d86803cad5158d5592bfcaf777034f4ca1c31ec2c | bb4e353b8b13bf74405c24fb0fd07a0cb1141d0c41b54bd240640cdec1942887 |
| Replace | `Campaigns/Sands of Desolation/Mysteries/Graves's Concealed Apparatus.md` | 8c8792cc21c808847777d8c2046ec46b9b5eb62ae1308cf926936be529574eaa | 2be9c5e09efb73b97200961766e7df29d386415bbbe234f75e445cff6f0ec226 |
| Replace | `Campaigns/Sands of Desolation/Mysteries/Graves’s Son.md` | 6fbe6ac88aab7b720426be0ebac3d41a9e2eb4b93dcccb6a8e193a9d208400a4 | e5095eafb590cc70a9e3b32b578b763f1b4586b2604aadb17e8fd8b05b66ee8d |
| Replace | `Campaigns/Sands of Desolation/Mysteries/Herc'Kane's Magic in the Necropolis.md` | efb9a2b98488caedc564570ac01d2702611322e8bdf58f777eaff974211c04b5 | aee2a7ec279e35a7a6a127e1d71f4bdb0607ddc5914cc4eda40de1fa8f61db50 |
| Replace | `Campaigns/Sands of Desolation/Mysteries/Identity of the Rose-Masked Woman.md` | 546e67de2802367ea9f74806e18510886ee90038540dd25b52aaaac2df541530 | 6466e79c76b3c800b26a9955b3b6ca4121483621fa2ff2ad5a4b72864585bbd3 |
| Replace | `Campaigns/Sands of Desolation/Mysteries/Jimminey's Infernal Contract.md` | 43beb0dd518e32c6674db1076c01db4fd57f71e8389cf1c9f853d694b53046b7 | 52402c11d66a516ae3750801000ce57887362847df4d768a17b9bc42acf4a450 |
| Replace | `Campaigns/Sands of Desolation/Mysteries/Jodie at the Northern Spire.md` | bb620988bcc5a4bd3a6811c27193cf5c8e6de616e91d2b4dc86297f15a876be6 | aab4acda00da4b7033934f9661b20947b90be392be9ff09e31be049fe0e00b15 |
| Replace | `Campaigns/Sands of Desolation/Mysteries/Karnet and Skeletor's Identity.md` | a9386f6982908881669b986efda187daba82cb44b39d6fe985a4bcad41c6c723 | db63aa78d7ba3ebc5f7f2db533b771f9b7c5d7ee092caf3e36b203be8bbf28d7 |
| Replace | `Campaigns/Sands of Desolation/Mysteries/Kris’s Missing Years.md` | a4b87cb0eff9b05fef2648490dfe4f0367b0de0ba5cc1a38986b11bd4f134904 | 18bbc2a29c9871955bae6b060fc8ef97fdeec064a86a633fed207727cc6f5c02 |
| Replace | `Campaigns/Sands of Desolation/Mysteries/Leshy's Affliction.md` | 48b80536b0c530546ce623044339fd781c269b16bd22ee5ede0bcff78d0f17f0 | 736d92aa17cbd9ca4f9ce90266b68f3cc55f3b4a7e603e19cb130740be8a0580 |
| Replace | `Campaigns/Sands of Desolation/Mysteries/Owlbear’s Vision of the Past.md` | e663a4f7a19d5c3bb2de5b2821b87ac54e1f0fe9656a4a14d35080eaf7ed52d3 | f9cca13655c81902286375cb2a1f2669058593e81e2fb9c4b8a11dd4c50be238 |
| Replace | `Campaigns/Sands of Desolation/Mysteries/Queen Isabel's Transformation.md` | a645152f09d3aa16dc86cd64649bccb3b925bad682d4d6fe1ed2f148bc4fcb8c | 22d3ae47094050246b3bd7344d1ca4d6615be4a1163aefb8131ce0365970ee29 |
| Replace | `Campaigns/Sands of Desolation/Mysteries/The Artifacts of Weary's Keep.md` | 983c07dc4f61faebd3536417ea62594e3f8097984f69e5ebfc93ed77eba67102 | 80baa3720a00e41471856af16f7c77869081c88c1004f6e5d181e9ea79d95fad |
| Replace | `Campaigns/Sands of Desolation/Mysteries/The Blood-Red Moon.md` | acf091ba6c42ea1c1c3113bc356e3a73d02e4f6c0361f9925fc768bae3a846f3 | e63a2e7aa3e33720ec0efa69ceaca204e52ace62899342eafe367c0dcdaa4548 |
| Replace | `Campaigns/Sands of Desolation/Mysteries/The Burning of Diane’s Home.md` | 0189ef612efb11370d2c30677b68d6ba789dd7dba91fbced729fd73a9dd1cd25 | 49dca70c603055878202fca8b66fd6310b8543ac1b97274fa23d3a4e2e6d60b2 |
| Replace | `Campaigns/Sands of Desolation/Mysteries/The Corruption of Weary's Keep.md` | 26bd306bf08727d9f4c82615dda557e980d5e568f9659a6d75d8478b0b3ad6b7 | cbbdd375ebf3ad59b368048c021faefc294722ff118e66bee6e33d85f7fa15ad |
| Replace | `Campaigns/Sands of Desolation/Mysteries/The Corruption of the Tower of Icarus.md` | effce0642deb8ddbd548fe2fd8165f32159287fc75d4336b39e3186349faeae3 | 1d1772b0b9fb22187be4a780d64220e47c285337b23b56a26477f0720f27fb25 |
| Replace | `Campaigns/Sands of Desolation/Mysteries/The Curator’s Corruption.md` | 478f4b63bb64577f14d1e43aedb9bdf2c79b19314c87560f405c9175a76ca482 | 219ac9de553540b3ff160b96619919f0bfb7c4de877e08147df5b9074d5d1867 |
| Replace | `Campaigns/Sands of Desolation/Mysteries/The Disappearance of Mirage and Jingles.md` | 719553aed9b0100c19df828e05520200ecd1f5927ea3eefdaa2006872e4afc70 | 8a63b1a2f788977866bdad9c5ad6ea9ee19ef04022a63c7d76029ebe573ff4fb |
| Replace | `Campaigns/Sands of Desolation/Mysteries/The Disappearance of Weary's Family.md` | ba4af889b609d851769ad42c2ff9a1df728d67e9277a62c355eebde642b60025 | 0a5d9c9ecc0ef421397bb6f4d0b8941ca4a2183ac1b382cf5b4b2100e269251f |
| Replace | `Campaigns/Sands of Desolation/Mysteries/The Emptying Necropolis.md` | 8547b4d7bbb71880bce6fbb73e80a7d362fc0cc27dd93be686f6f8c227c2c653 | 50ae8ce55b611ec7397928e98d15eb87fd7c440c54491afacea1786aa31ab26f |
| Replace | `Campaigns/Sands of Desolation/Mysteries/The Fox's Rise to Power.md` | 548f878cbeab4555ad0eb093a5a44b07092e62f713c71ef91863a19e62161c1f | 04092553405bbe0c81d3a49e0759825ab1ee8f3bb43b0fb6c9dabac9683f864f |
| Replace | `Campaigns/Sands of Desolation/Mysteries/The Fox's Token.md` | 550cc2baed6ed5857d01004676b4f99b8abaa87fee4466b900ed927c6aa27289 | 6ea4454c560c63b53938fd04b6feccb35fbe4e9247791777d35ebfd2eeb1c822 |
| Replace | `Campaigns/Sands of Desolation/Mysteries/The God of Undeath.md` | 904dd8ad4f367ee9a92f5394f217cc06deaf950cfd966db9755c92568f0c3ea1 | 9b0523338926fdc732465933f07dfc7c13f872957d65d29ccb3ae27160b41146 |
| Replace | `Campaigns/Sands of Desolation/Mysteries/The Golden Eye of Icarus.md` | 40354c789398bd2893d7c915c82639e7cbe9586b918e21bde67baa4d6d3b6e4d | 5bd2ef12c0d0b94a6f70f03b0027a4b603be63b0d8c82a965c2d7e4548059f91 |
| Replace | `Campaigns/Sands of Desolation/Mysteries/The Green Haze Above the Shadowfell.md` | 3213d8f4be4f75e18af054ea0b662deb698f5ba2348522c4f035d9d739163296 | a9b318cffe943106791e4d3bbdb7aee79e5903ec77bdba6f7669026f887ed46f |
| Replace | `Campaigns/Sands of Desolation/Mysteries/The Hemisphere of Gideon.md` | d837c7765ca1215f09fe0090ca3f1f8f9c201e35c4fe4f795b301aad7f35ad4d | 03ff1cf996fa28f5e0eeacb522457bb3ed622cf46484d1254829871fd96ab5f6 |
| Replace | `Campaigns/Sands of Desolation/Mysteries/The Identity of Soren’s Mother.md` | 84f6b4e4d74395d18f86cfbadca09673e42228f8e18320d5604a7396570fb4e7 | 1e4b197cc188be1552133343b2dc191dadfd3b4038c38dd65ace1b5b00a2d919 |
| Replace | `Campaigns/Sands of Desolation/Mysteries/The Infernal Armor Markings.md` | 7624f87dcaa5982241fdca5307723be5c1738278c9c89d303dbc7dce072e47aa | 6c30394a7edd652c71ce3673f54c3ca18cca1e9c2f90ddc52e6570b6339b816a |
| Replace | `Campaigns/Sands of Desolation/Mysteries/The Longevity of Arcana Unleashed.md` | 6795af2ae5fd54cd7a788fc15f0db7368f3c97ee93026dd0d62c4fa7f51dd770 | d9a8fe17d7c3bf2159745ae06ee0dcb2a32f2a8bfd26a7ce890cac98620807a3 |
| Replace | `Campaigns/Sands of Desolation/Mysteries/The Mausoleum’s Unidentified Enemy.md` | bc3fbcfed5dd130d877415a11045ff9d39958483cc5cbcc50853c07f3f3bdd83 | dd39c459d48f0813efc8a61fbf20ca39096cc597435c6d371e33156065063eb3 |
| Replace | `Campaigns/Sands of Desolation/Mysteries/The Mysterious Crest in the Shadowfell.md` | 054ea2507de3bb3677652c19e0a2c7373593f542e19863917db22b14df960bac | cd2c15020947c82e249dc3b6a9927802f8c4b658049e6dec3339f2473e461f73 |
| Replace | `Campaigns/Sands of Desolation/Mysteries/The Mysterious Spines.md` | fad3aeb511143d95a6fae6a9bdabea3e896287f6082efff4f0a284e3cb367f1f | c9ae59218e3f67df4f453bb958de3d07930ef56e30f0a2080b469f5a92bf1ab5 |
| Replace | `Campaigns/Sands of Desolation/Mysteries/The Necropolis Death Gems.md` | 7c7ab9377cb0b5a5fd912dce5d57282df3be1d41f479c4e6d9f8597e59901339 | 7f866ea7bf3dae3fcec5be1b884135b08549f7eb6882ce75ca92e62cb912abc4 |
| Replace | `Campaigns/Sands of Desolation/Mysteries/The Necropolis Experiments.md` | 146f6e5ee08e3957724d597458860f1abb4626c28d23167a369702a0163554db | 840b9047d0c9f1f5f264bd7110db56c537211d7fad906acf3142eee3f8cd7204 |
| Replace | `Campaigns/Sands of Desolation/Mysteries/The Necrotic Spires.md` | fc03c9a25309e971bd5cab9e0c9fc52dad6e72d44ee5825efa4a0ffbceb38b3e | 27fb9744d362aba2dfa56efbde973014772d51c08b55611cb1b87e8045f85d55 |
| Replace | `Campaigns/Sands of Desolation/Mysteries/The Purpose of Arcana Unleashed.md` | 26a4b3ad2a6c49a63104f83a63f58fc707d77a92f23b761e0b789ed4b14f01fb | cbe95784d0e7f33029c8d7f3b115acbda75ad9f0841fa464ca51604b9a1925c0 |
| Replace | `Campaigns/Sands of Desolation/Mysteries/The Raven Queen's Imprisonment.md` | 5ddf8eb35c4662b51a7cd545841ef656213feb9f4eacc8ee6dcf37359e9edca6 | ca7105d943ff6fd83b4addf700a8465eeacfaa1c659317fcfe70c1246d769957 |
| Replace | `Campaigns/Sands of Desolation/Mysteries/The Rebuilding of the God of the Deep.md` | e81abea2ae14101a7ef93e243cd4a77f31b25ebe639d3273f9ab4080678ee9b9 | 2c7bd39a0d59b8146ce1f05a41ce6e19617a3ee3700e687dfbae52b67eecec0f |
| Replace | `Campaigns/Sands of Desolation/Mysteries/The Receding Seas of Astofen.md` | 80789321716be6162ee08b0dcbdfdb3593f047a932ee4e24858830cf2bb724d5 | f60b1829d707dd33e2a35a534877fe6739b5957183fd4514147fece9224ed334 |
| Replace | `Campaigns/Sands of Desolation/Mysteries/The Regenerative Material of the Necropolis.md` | 4fe67b43545ce02938f612e63a54b2dca252cdff3e2ddaee075da24a513f73f5 | ad4b157b1dd1d707de4a3fc855f136b1020e56fbe9b1b18f16ab6caa4b7883f0 |
| Replace | `Campaigns/Sands of Desolation/Mysteries/The Rejuvenation Engine's Potential.md` | 49b513640c30a4fd1175f36ba82850d5eed70bc541eb02d7d0d62a221b244924 | 2eb87309cac7106ba38ac98b77d64711292d23482a7f2bc9620a1259a35c3a62 |
| Replace | `Campaigns/Sands of Desolation/Mysteries/The Second Portal.md` | 90f5a7d8bc11d790f0e3165916dbd05e7af797f1535ab1a5b45a0e7b959c4d18 | a4ce5ac88b6ce76fa142256a045de5d6c63bcfa1ab276cec1aaedac8075d2f63 |
| Replace | `Campaigns/Sands of Desolation/Mysteries/The Separation of Arthur, Damien and Soren.md` | 8c2a2c542ea891023dd1ffcc9a472f544c9b35544fe11df8f9836cee4efceb45 | 5c8575e8f66e2bcfeb1f836ed6c1ac39eb456bb183fbfc18935f0e9829cbbc66 |
| Replace | `Campaigns/Sands of Desolation/Mysteries/The Spirit Walk.md` | 11552aa5010b24dad0a9c2c3b17829f0c3d31f924035cc7eaa1c9e76035a0149 | e7ba8ed5701020b10bccebe095c9361f3bdba82f9277af601426a27cb0028d05 |
| Replace | `Campaigns/Sands of Desolation/Mysteries/The Stellar Alignment.md` | b936f5df9c90b33724f6d03545d2c4e2e6c4c3dc8e8ea0202c78a071591915ca | 72a26a061d9cbc1370bad976283bd04ddc71ae42c4fece51093425b1cbe209b6 |
| Replace | `Campaigns/Sands of Desolation/Mysteries/The Watchers and the Four Tombs.md` | 2c4d8b997e755210b5d296db7acf7ce50d826b9323b16f7958d8c0b6865f4fe9 | 2d44c582b599910aab556f56c71ca1e72f66e04d9fa47b00c416840aa6523d9f |
| Replace | `Campaigns/Sands of Desolation/Mysteries/Thornwick’s Capture.md` | 50e624399d27f286ba9d8862b25a2501f6e5455b36962d235401f7ff786b7083 | 06d3d1d8f180e53f1176d10b2884fc5f872cd69b8a2e22a6c2bda357d01140a5 |
| Replace | `Campaigns/Sands of Desolation/Mysteries/Thrax and Drax’s Draconic Form.md` | ea061a644efe1d96f2c3db2f211d250d03ed0669ba616c98bdd1c094db7fa485 | b14e174dade52e4c0d7d6bf2cc3221aef23257342a250c788c054493fb288822 |
| Replace | `Campaigns/Sands of Desolation/Mysteries/Waffles' Affliction.md` | cc549d481a5728c5413324363680495629c556ae629e7cd164220d84afae7032 | 98940e2c63e8a3bf4d9348a5917a8f697c05f72e188af038e5d9ca257899b593 |
| Replace | `Campaigns/Sands of Desolation/Mysteries/Weary's Vision of the Tree of Life.md` | 2f5db1466991cac682dc92c1cfca9d8b9e1727f9957c316c899b57785ee45f3b | 9bdd905762b8ddfd1a64d9422591757423d2491fdc53e3f11d64bb497d0462a7 |
| Replace | `Campaigns/Sands of Desolation/Mysteries/What Became of Falatir.md` | 18262a4d0d690bc05395379f1c9b40d965a97054b9fd3430dbcd48a60f151ede | e9e0e82089e4c68e87a3804189cfa1309b2fc54d791701c8fc682bb62cf8818f |
| Replace | `Campaigns/Sands of Desolation/Mysteries/What Became of Grayson.md` | 223fe07b879ae08e345a027683da7bdfd1661fed42f7b53e17dd33363caaedd2 | b4bc9a49de487ff18283e4b360760edb51664889d2ae314f77fcc193c1452519 |
| Replace | `Campaigns/Sands of Desolation/Mysteries/What Became of Havoc.md` | 9e7a94d5ae1ff8f44e0b0e91350bf982f462b3b6a4ce4d11ced9624d8272df46 | 1df15ba2dcb73be839fbee5df0384864e72c1a608d719f9afee1465aa62f7d05 |
| Replace | `Campaigns/Sands of Desolation/Mysteries/What Did the Caldera Obelisk Do.md` | 332c827776dd0546ab5ab3c275fb2d23dfb3f4bd20fe809656053e9774afbbbb | 330055a2b149c32661601a5074e1f188e33ea202f19228883ec7295ab94563f5 |
| Replace | `Campaigns/Sands of Desolation/Mysteries/Where Is Thornwick's Son.md` | 9199c775bb10fa7b98ba43245833b396e2f0454896acdf94b96251510040658e | 3a3e62cf8188a53ba19bc6e882a2547de25ad65c65b0d7e6b2bff6014c18d7ce |
| Replace | `Campaigns/Sands of Desolation/Mysteries/Who Devastated the Outskirts Settlement.md` | 1985df95e4d03fc3092b0aa73f7e8557d90cf2bcae8257738975f90c86999800 | d40204acc0df5a391c27969a8eda5431d8f1c0b7fc292d10ebe8bac13ababbf7 |
| Replace | `Campaigns/Sands of Desolation/Mysteries/Who Is Amorpha's Dream Visitor.md` | 25c8bffcc4db5343098f10f8832bfa942a1b2ecee9824e475bffbd0805f63ed6 | 048d04b8f22fb78c735aef203309748b5f9ba1c91ffe435a9afd755fa9b21f8b |
| Replace | `Campaigns/Sands of Desolation/Mysteries/Who Is Behind the Duergar Raids.md` | 9012e45bdf26e4c3c3475bc8c2dd23ff60b52b332897c800eb4252c7b849cf3c | 888e8714c57d8f3ddaaf3ecdac2fb320ed576f90af538c463e3561904b425a4b |
| Replace | `Campaigns/Sands of Desolation/Mysteries/Who Is Billy.md` | 437facf2e2ee3559c5170ac4ba34c0d7629845eb7d06ade81a4d1133e93765c1 | dc47e5df2ff523ab8b28565f99003cb2acd2c1c6193ef1a14bf672da1db80c3e |
| Replace | `Campaigns/Sands of Desolation/Mysteries/Who Is Following Veldrin.md` | b5cd00c0a94698b958b256fd03e41e9259210f3ee0d885c901bff14b9811564f | e086911c5d4acfb52f2512c0d286c208bdeb0dd33eafd8876cfc9ba6b964bc77 |
| Replace | `Campaigns/Sands of Desolation/Mysteries/Who Is Luz.md` | 9ec357904339df36fad3049a0a018a2d9955575ef0e8837bcb6aa21cf289866c | d22a06bf3411039a81855d50c7ac39865e9c62e6af3b622e9aa4f052d6d4b1bb |
| Replace | `Campaigns/Sands of Desolation/Mysteries/Who Is Pursuing Jonks.md` | 9ea37d1c2a827a48004f75c64577a16a9338e6f1033817346c8fa39b15e62890 | 0af7070cf47a8e5fb45d663bb07163619d14b34264a1d96c52808964b4873af1 |
| Replace | `Campaigns/Sands of Desolation/Mysteries/Who Is Pursuing Qhira.md` | ccfc9f26569ff5e3bd0dce6b7c7a6e4cf21868a39373b1ec863a18ea8c602c01 | c84dc3a9beee3d67c5061533d7273489f20d6b0f202485bd881d8c6175d4b8a5 |
| Replace | `Campaigns/Sands of Desolation/Mysteries/Who Is Scrying on the Party.md` | c278b24806a01b3c88d94548ddadff0d36ecf7257bc59093aba475b553c2a5c6 | dfb801e31e93016fb8cb634c03b1687ded8c997d1d51a35933398c603cdf2778 |
| Replace | `Campaigns/Sands of Desolation/Mysteries/Who Is Zorth's Master.md` | 0c2b472730f89960d79b8faae6821edf018221274c79f6333dcc074930481b2e | aa4a6cca471c56417c373dac9f0942204f1c00865bbeb1c6f1ba5a1ef70ea26a |
| Replace | `Campaigns/Sands of Desolation/Mysteries/Who Sent Diane the Sun Home Note.md` | 97417026cdc98bd0e4a1e7449ca77b40c433523129e8e5da0d98dadeeaf85dbe | d071846a0690b8bbe845f844a47dbd87df968b3642ea79a7c1eb32f543a9147f |
| Replace | `Campaigns/Sands of Desolation/Mysteries/Who Warned Diane at the Foo Fighter Border.md` | a12171a48e0f111c7688270b6878f5f3902ac09c93b56674874602f30b962148 | 130d130797fd16cf3e724455056978d704900f0fe61845c30570fbe628a3e1b8 |
| Replace | `Campaigns/Sands of Desolation/Mysteries/Wynn's Curse and Exile.md` | 6539063c696d0ecc232d54f627282c6f7c1a9eb1ac8fc5c701b1638e21742738 | b64aebe4e8f59a44a23a039250b34aa42cc65a33aa2b624622fe7e9927e62731 |
| Replace | `Campaigns/Sands of Desolation/Mysteries/Xerac's Iterations.md` | 0e221d8bb6c3684ea779ec1cb9ad1c04fe467c85befb5f228a8fa6ebf1b4e897 | bfb1920f545ffaa5edd140485317c084d334a1ab4c61a942866841ad2e765ae5 |
| Replace | `Campaigns/Sands of Desolation/Mysteries/Xerac's Shifting Scales.md` | fc33a7f07b65c8e8bcfb6a04cd056429e3ffddcf35c30fcf15d24bdd9499b7a4 | c4f34d31546f7d91cbcaea57682ac5a6afaf8604964395c60d57dfed2ae0bc0a |
| Replace | `Campaigns/Sands of Desolation/Mysteries/Zorth's True Nature.md` | 2df35bb0512c17148e98e9c3e47c8131ff8adbde2a245d3e0d01ac2e8beaca38 | 3623daacc9a19661f9cb488b767e77784c29a46ecdc4539946e83cb5948f8df2 |
| Replace | `Grand Campaign Review - Progress Report.md` | 204e58fc357d745d0fdccd931ec3f5390cb76e4c48bf7a84134badb85d98b471 | e25a6a5a96658afb93f58ffd1cb8eb82d6675bc82c4009285884441ce66af397 |
| Replace (append only) | `Reconstruction/Sands of Desolation/Grand Campaign Review/Master Review Register.md` | dfdbe293e7b8268a3e33bca03dd558eb18734e59a3d7e578b84a44efc23847d5 | 5bf4174262931230fae1c9ecc0b3cc87ca06503cffc08c993813ab36486fbb62 |
| Add | `Reconstruction/Sands of Desolation/Grand Campaign Review/Mystery Continuity Register.md` | — | d26e72c8656e127a46ab2b213196a254345f1ff0a89a542dab3229c97148728e |
| Replace (append only) | `Reconstruction/Sands of Desolation/Grand Campaign Review/Review Standards and Scope.md` | 89dfaa334ad9d7ea9b9f6d2071c1d99bd27cf4bd8fbdcabc6122c9877eec3d3a | bd02fbcf915c0b144d7ddecae209d32d998371f38f91b9532f72a2b2f31b21a7 |
| Add | `Reconstruction/Sands of Desolation/Grand Campaign Review/Stage 7 - Pass 1 Review.md` | — | e4c7cc05f5f4a37024848e49c68da9f1b220b2208a0dcc2f4162bd47d8dd8b81 |
| Add | `Reconstruction/Sands of Desolation/Grand Campaign Review/Stage 7 - Pass 1 Import Manifest.md` | — | Self-reference omitted |

## Static QA

- 80 unique existing mystery paths and 80 stable M IDs; status totals 34 Unresolved / 29 Partially Answered / 17 Resolved unchanged; review queue 17/20/21/22.
- Parsed before/after YAML and checked exact authorized delta for all 80 notes. Alias metadata/control once per note; only the approved two people-link corrections. Original bodies identical after removal of inserted alias control. No other fields or prose changed.
- 600 populated metadata links resolve uniquely after deduplication: 306 Creature associations, 123 Place associations, 13 Organization associations, 79 firstSeen, 79 lastSeen. First/last anchors in order and in scope; one intentional null pair. No duplicate association targets.
- Existing 3 DataviewJS blocks per mystery remain byte-identical. Full viewer and homepage sources unchanged; predicted baseline total 80 and open 63. Actual plugin rendering and Git checkpoint require owner Live Review.
- New continuity register and Pass 1 review note links checked against existing and new note paths/titles; master and standards appended, progress updated. No shared template, other campaign, source/journal, character, worldbuilding, item or quest change. S91+ integration deferred.
- Archive checked for exact paths, count, CRC integrity, and byte equality with prepared overlay. No independent local import, Git action or live plugin verification.
