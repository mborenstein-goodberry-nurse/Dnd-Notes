# Stage 7 — Pass 6 Import Manifest

Extract into root of **SOD-Migration** after approved Pass 5 import and local checkpoint. Baseline: Stage 7 Initial plus approved Passes 1–5 overlays. Compare baseline hashes before overwrite; preserve divergent local changes. No move, rename or deletion. Do not import to Production.

## Exact inventory

35 Markdown files: 19 Astodan Organization notes, two shared templates (Mystery/Organization), seven What Lies Beneath mystery infoboxes, five existing review/progress documents and two new review/manifest documents. No SOD mystery note changes.

| Action | Relative path | Baseline SHA-256 | Overlay SHA-256 |
| --- | --- | --- | --- |
| Replace | `Campaigns/What Lies Beneath/Mysteries/The Mystery of Noctis's Imprisonment.md` | c00133dc373d18726b979cb918a77e816b1dac7d6ef54546d6feb34158b71e38 | 111d2fdf73206196f85c76c964a6ec02f8fbf6666352784a670047ad8603c268 |
| Replace | `Campaigns/What Lies Beneath/Mysteries/The Mystery of the Stolen Artifact.md` | ac918e41a62bff1f32718dbc279c4489bd773cf1118bc4f0a446833ee8af6352 | c801b27d5ac5129ea08b6896ee89624244aea8850d8eb2cd143f93042b41867b |
| Replace | `Campaigns/What Lies Beneath/Mysteries/The Mystery of the Wasteland.md` | 87c2e2a8338ff80e3e5d925ea1f8dd9c59c6ed9b13e149b765dd94fa5aa41aaa | 3f40ae6ed8b2a4a19c157c621219ee3188c82404bba8ad908fa45c0ebdfe1bc7 |
| Replace | `Campaigns/What Lies Beneath/Mysteries/The Truth Behind Shayann's Banishment.md` | 11c58e71fa7e8a82cf409fbe80e029fc5dc90be8d1ada69c1e017d90c48e786a | f68470fe5f7493195908528bcc532b0f443f619378731cb84d9608e41fdb64a8 |
| Replace | `Campaigns/What Lies Beneath/Mysteries/The Visions of the Wasteland.md` | f7c462d060827aba9ee21c6fa23a983893e89b106480183f81d5f2d5caef77c7 | 53fd9da4338e080a0545b49bed56c96bf6cacee41cc5e12349e766159ce97203 |
| Replace | `Campaigns/What Lies Beneath/Mysteries/Who Created the Cracks.md` | fe4dafc20a1d8997852c2b525847a1000c04fc0dd4172a64f63a3b84f0670f0f | 3874362a7b85f69ed5ec93d2804c265ba345511078fb8ec15c71e3c25000f8ef |
| Replace | `Campaigns/What Lies Beneath/Mysteries/Who Imprisoned Xethra.md` | cec06f9bdebe7d84cccaca2654edd6ee6de11602b098c3263af80df4b8dbca08 | 43189bbe5371da6f4efea240b546c1f72b8267942ff0d3d7bb298192fdab32d1 |
| Replace | `Grand Campaign Review - Progress Report.md` | fdcff2d685ff97e78fcc6f9a5967bba8eff99306d0faaa2b791aadd83fcf8f17 | a1ae735c36eccc321faabcf709a874275fe11195a00be1d5252bdd432213d23d |
| Replace | `Reconstruction/Sands of Desolation/Grand Campaign Review/Master Review Register.md` | e3567fecf7290e62b455ef88edb458d7ae8790ad33babeff01fddd3f4dc1cbf7 | 97170b7e31ec3fdc9be8cab484c39bd2fd49c5ffcf1a84123f04c705e9686dfc |
| Replace | `Reconstruction/Sands of Desolation/Grand Campaign Review/Mystery Continuity Register.md` | c86d88a3ad993f0487e814e11cbb318e54160bac6e4c621c821f1602f90d7dee | d212c1dd300fbcb09f3f9e1097f7c46b2ef4b16a72a9949da41cff804b7a55eb |
| Replace | `Reconstruction/Sands of Desolation/Grand Campaign Review/Review Standards and Scope.md` | ebd970af65844630cf4a73f8dcf715c147af310f531c5a9ef18d553878ac8ec4 | 5991bab3de53991f2f8ccb45f8f2afb2eff81f4222f91603fc5bab6a6e91f336 |
| Replace | `Reconstruction/Sands of Desolation/Grand Campaign Review/Stage 7 - Pass 5 Review.md` | 5a8277ecd56d8c7a8856bcd910943f4dd1b9daade9fee977e8ac3eb70c399689 | dd9dfe8e6670a312f1048e9710f991f226c687748de73b65e143bad6c4636630 |
| Add | `Reconstruction/Sands of Desolation/Grand Campaign Review/Stage 7 - Pass 6 Review.md` | — | 8dddbe08baa5ed540b61cf7743360be14785e12e248461906736523aee77d7bb |
| Replace | `Worlds/Astodan/Organizations/Arcana Unleashed.md` | e8a7b21a0e0453b8d7febc1744ed8ea63437b58e85129cf842e0d5442bab8fc3 | ba3f2fc9bd76665b8ab6848df59c795ca4416d7710862a3228fbd916fdd15d5f |
| Replace | `Worlds/Astodan/Organizations/Brutalizers.md` | a918295ff4f781861c6fbba6d433597075fb22514b9ec844380bd19d3ade1246 | 8a42bf840782440e19849e4f6c02f7b1e3c76180c100b04047ca95d121b6f0b8 |
| Replace | `Worlds/Astodan/Organizations/Cult of Bones.md` | 59e0d3c6ad9ffd3d26b43786fd7829c925c592d36642af71e1450c926bfe0729 | 1e5caa18f446a0f02a74098722958effa11d0d3fcd3d92406063a72e8c5e2473 |
| Replace | `Worlds/Astodan/Organizations/Extortionists.md` | ad7699ae2dab94b5e48c4f15bb7b2635491a7ecd56ccaf009f398084c1125787 | b8b972c6027c6128ef42ce0e6f7a5066663136929dcd46fea7143a9ee80e6bec |
| Replace | `Worlds/Astodan/Organizations/Fey Fairy Alliance.md` | 386364a8138b4ca9f206008fcb0fd26039e91ab3fcc01880c7aaecdba0771e58 | 1ecc29ffccab5b0c82ca60224a609d666f338555e1be21ddf8a08abafec04f03 |
| Replace | `Worlds/Astodan/Organizations/Grand Arbiters.md` | 884e1325e30218ca5ce78de4472769b501ef4d5c6f1b7735787fe5561ccc70e9 | e3c3887407206ad36ae9b6001e6f63c9e118e77998849ec3953ee7c59b14f7cf |
| Replace | `Worlds/Astodan/Organizations/Guild of Legends.md` | beb493843e066b2b2fe966dd9c1db72f002f79961b5afd3aff8c5f327c0069c2 | 70837fac956ac1773481de644b8f16b6bda8215c989e7c34874a7e55d57f5a62 |
| Replace | `Worlds/Astodan/Organizations/House Belladonna.md` | 0af47eeba54e5edc055c918ff8647de7589e8fa08db86239d69083b566a2e09c | 70e2d7c21c65de08e93523b8d7dc597f374833ca9d208e01d471c9f0ad02782d |
| Replace | `Worlds/Astodan/Organizations/House Greymont.md` | b4dd2ddd06c31adb8ee87676a0855cade223f589d22d58d15e58159b807be012 | 268de30e3071d35cf966b6456ccd9068b5bc55f51476d378d488b850606d187b |
| Replace | `Worlds/Astodan/Organizations/House Veldrama.md` | 355dbc0fe776a291b78cb53399bd1f2ff9d244c7c6a7e0a0e351a1976ffe158b | 55fcd786c1d299bda3c18dee03fc3982b5b54f0e84114fc7172cc3439f8b8290 |
| Replace | `Worlds/Astodan/Organizations/House Waveland.md` | afe2764bc2323fa7b9e676738be39c09b4a4d72cea11c4cd9f81bc4ab6da58ef | 7ce3cc3581c11e2e2f21a6603d15a7feeac21e69b509f7421431b4a00140ca72 |
| Replace | `Worlds/Astodan/Organizations/Hydra's Heart.md` | 65189ace174a9dc4c9930a9e3245ce501d85ac08f30d6ceda9111374e02a69ec | 1022cd51c702b1b5d0505aab390374b71f955a93b3e8239697db828ba896692d |
| Replace | `Worlds/Astodan/Organizations/Mechanical Wonders.md` | b58f4af4b56d1cd1635dc4349cdeb7a1168dbbf9765ddc9b321c2c78c230fb5b | d00bb2a630a0f3168299dc5602f5f7d633bd0cb7538e5b0f81d1f436427cc6f2 |
| Replace | `Worlds/Astodan/Organizations/Old Guard.md` | 70409dd8747bc90ed647f8309f979324b13ef3f11c3cb582fcc44ee82c6f08ee | 13f709bca35b953b242dacb77f9dd6f68afc7584d17fae7778c9b2db412c9ff6 |
| Replace | `Worlds/Astodan/Organizations/Outskirts Clan.md` | aaaa792116aa89bf56f8196a64dfee9eeb3c31d5a6616ec7b8b27c86c9c52007 | 5f7b1982cc9a83e702a17c561602b7eb7bd88ccff78d748b0304704c183f6175 |
| Replace | `Worlds/Astodan/Organizations/Phantom Blades.md` | 53f498ddee1f40203aa9c82caf31c6a1938bdc91b781a7b05b7ac3fd8b0a6dbe | 835871dc300ce7ac741fb43c80beee92248fb9d3639f0a5aeba39780913fee2a |
| Replace | `Worlds/Astodan/Organizations/Red Church.md` | e98ad2142d9ec2cd8b9ff4782f6cc1b1871f7f40c511958059346d1797abba56 | b42cf9d1c22364b46fe6e07457fc84f995f553191f068c5ab4591fbc2fb76076 |
| Replace | `Worlds/Astodan/Organizations/Red Templars.md` | 2b00f8984f1cbce700e13bbe38cc4008ab20d35b92bee286b168b8dda01f7a83 | 45d28ea56af934f29d0ddc17efafc51647e0b5e456821ae867822a58f7e195b3 |
| Replace | `Worlds/Astodan/Organizations/Vindicators.md` | 6d2ea4df99f9da5bc44fa247acd8e2fa10598f8ddd0afb84fc2af8f65f52e0bb | 05a3d69ebd33c21aca0866df1ead1f2b1096098ff4bb277f417beb1827d563ee |
| Replace | `z_Templates/1. Story World Templates/Events/Mystery.md` | 9d3fe7de567912947551d78d1afd04bad6a0161cd67c77faf7b39718ad7155fb | 04d3fc5e66a9993bb157f06e150ebe6f15f0147484a1ae6739dd5e07f5e1ca18 |
| Replace | `z_Templates/1. Story World Templates/Group/Organization.md` | a0e79600e00413e47debd24af469cbf7596e392f1f115317100ccdb39b8c15df | 2765cf47c037ba30f4016df67e59c5df5003f568efcdb20dfb11dac9ecf23cf9 |
| Add | `Reconstruction/Sands of Desolation/Grand Campaign Review/Stage 7 - Pass 6 Import Manifest.md` | — | Self-reference omitted |

## Static and simulated QA

- 80 SOD mysteries; 33 Unresolved, 30 Partially Answered, 17 Resolved. All status/discovery/association/evidence unchanged from Pass 5. 607 populated metadata links, 853 body link occurrences, 50 quest links and 4 theory links validated.
- Exact byte-delta checks for aliases additions only in seven What Lies Beneath notes and shared Mystery template. Organization metadata and previous queries/text unchanged except conditional query and Arcana Unleashed manual list replaced by dynamic output.
- Simulated execution of full viewer/homepage, all 240 mystery query blocks, 134 People/Place reverse queries and all 19 Organization queries. Seven display 13 rows, twelve hide empty sections. Real Obsidian rendering, Templater/Meta Bind and local Git remain owner confirmation tasks.
- S90 cutoff, S49.5 excluded, Stage 8 residual classification, live integration after Stage 8 and v3 deferral unchanged. No other changes. Archive exact entries, bytes and CRC verified; no independent local import/Git.
