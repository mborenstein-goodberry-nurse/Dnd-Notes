# Stage 5 — Pass 3 Import Manifest

## Import instructions

1. Extract into the local **SOD-Migration** vault root after Pass 2. Paths are relative to the vault root.
2. Overwrite only if existing files match the projected Pass 2 baseline; reconcile any intervening changes rather than blindly overwriting.
3. No manual deletion or rename required. No Production branch operation or source/template modification.
4. Open [[Stage 5 - Pass 3 Review]] and confirm the six Live Review checkpoints before committing.

## Exact inventory

31 files: 19 existing Item updates, three new Item notes, three narrow PC profile links, six review documents (including Pass 2 closeout and this manifest).

| Action | Relative path | Previous SHA-256 | Overlay SHA-256 |
| --- | --- | --- | --- |
| Replace | `Campaigns/Sands of Desolation/Other/Axe of the Dwarven Lords.md` | `3c66a84b3b89d0648fdb97a394abeaf87ce5a03e58cf5f831174bc3e80a152b1` | `44bfae149f51911d2cef95a9bf83966922ac8cf98bb8ce3281259b34d488b792` |
| Replace | `Campaigns/Sands of Desolation/Other/Broken-Heart Locket.md` | `52fead67a31db15685f9851f16d6f5824ced60232faf7d1db05721ae678f75ef` | `a661ffd4cfe805789c036eb9591c2021931aae13d5f67dba3123b3802cad5c00` |
| Replace | `Campaigns/Sands of Desolation/Other/Counterfeit Deck of Many Things.md` | `7af506ba946ebfb686370208536787aad2a1adfb323070cac2bf6e44dc9ccfb8` | `9f982edf5e2a487ded99a379d065b63d9348c737998fe717dfa9a598d6a65fe7` |
| Replace | `Campaigns/Sands of Desolation/Other/Cursed Skull.md` | `cf3b3d3bfe6d1a32aeb17aec6ffc76a603ff0510a56edd58e4e5dffefaf43fe1` | `8dd5bbb3de89402b5c9594fde7afbd708de146ea565660a2a5148a23cfdfcef1` |
| Replace | `Campaigns/Sands of Desolation/Other/Death Gem.md` | `c66c168df307013c8898ed677811bc34786efbba47b1b7be37265017c9b52f8c` | `9ad92fc841e5897f905d3e0d4563fbd4837a6ff75567ec5b348112c47ba41485` |
| Replace | `Campaigns/Sands of Desolation/Other/Deck of Many Things.md` | `b0ea6404d305eb8f406c00215bc98588d0d782215ad95b22fda0d731bae9c01c` | `8a6b224e6ca00e5fb9ee72382bd286a5b6bfe35fc20562250eaa2d6167781b6b` |
| Replace | `Campaigns/Sands of Desolation/Other/Full Soul Gem.md` | `c6a45d8242d95d010e8b13ff578e96011d410654478f2dd54369b65738edaf3a` | `27df5aa4a573944ced3969f34706f1638d5f365329ab9a46accc63375d705d86` |
| Replace | `Campaigns/Sands of Desolation/Other/Gold-and-Silver Crown.md` | `2e0edf5bcfef74b8a00473105d47dff6b4884e6c29e453eeeab5cde091c03d8b` | `1165036d417dd669ad4f8d8b4735c920a8003e5a4db795e0504009bcf2657f09` |
| Replace | `Campaigns/Sands of Desolation/Other/Havoc's Sword.md` | `c7dc91d71a963282b4aef36462df9d19f23f7e270bd47d46a33186ef071dd960` | `35333620674205af357f68eb5b4665d2d6072ae8ab19eda8151469c3c6618488` |
| Replace | `Campaigns/Sands of Desolation/Other/Light Bomb.md` | `c71c821a6fea64f03f1d781e7c26f38cfb4d61a487833ccf757c7bd22565b189` | `9894e57499028b76a5a173aa9d8010157b0bd22a4577f374007d7fa2d2ae4d88` |
| Replace | `Campaigns/Sands of Desolation/Other/Lunitari's Opal Pendant.md` | `3a703bd7f3b9f24bb964ef08a65d597baea0559efeac58ddba7c4ecf6eb11468` | `b5449ce64b58a51bfb65e9c612105f6e5061f0a6aecbc742464a1b529cff3286` |
| Replace | `Campaigns/Sands of Desolation/Other/Necroegg.md` | `f2444a0beeee68e346800aa18935d163cc988c24be315c8915cbfdf4ced3e336` | `2635343f45733e97ebd99265d5166bfdfad45fa084a3235f432e697e21247df7` |
| Replace | `Campaigns/Sands of Desolation/Other/Necrotic Focusing Stone.md` | `fb9a540b8600b657968ce04dc89f52e1a11245fffae9a4372e5a1c8b93a52c5c` | `9d71a7caaab8245140ae2eabc7b2e06ecad0d94334a547156b569b865f921e69` |
| Replace | `Campaigns/Sands of Desolation/Other/Necrotic Infusion Hammer.md` | `9fa4c82c686ab23352d4df10dea0d005848a22124f81d792e60023ef454215c6` | `bec3c652ec362c8e4d8fdf2cc99d4be11c96c58462e3ce40e1902f7c7fdffc9d` |
| Replace | `Campaigns/Sands of Desolation/Other/Necrotic Infusion Scroll.md` | `66d2bd6133b449601371c1fc25eebe12bb93f9a95b35970bae1fe71462c546f5` | `c2f4009d1e1274a120799daf45e3375edf3aa1f2808b36120986d076c1516ad6` |
| Add | `Campaigns/Sands of Desolation/Other/Phoebe's Amulet.md` | — | `99b2b59f8dea81be5981384d8ad85566a7b929e7ad5551fdba569258b687f6c0` |
| Replace | `Campaigns/Sands of Desolation/Other/Phoebe's Elemental Bracers.md` | `3a1bb1e0a48d730f51777eac83fed793e73a59471551960398bdff1e8c633f14` | `005ea1caa66176eb1e5c6b3a7f685d29fd2432462e3e46310c20163c097e38cd` |
| Replace | `Campaigns/Sands of Desolation/Other/Raven Queen's Orb.md` | `e82b7519e3f427930e50ddbb62a15def61e2a9165b82a75cab5c4e3e8d4f3c6a` | `15a96779b8b6466f960f4c0e52c2c0411da3cb115859439418f6ef9469e1c8a7` |
| Replace | `Campaigns/Sands of Desolation/Other/Rejuvenation Engine.md` | `4d129c724cfdc7ed82b53076e76c9ad2b3d39ac16daebe71d344f3acadd6c3f4` | `32d624c31f8b5b6a915f55e1d1a2cfb040995ce09d6175c180c773c0ce9f01af` |
| Replace | `Campaigns/Sands of Desolation/Other/The Fox's Cursed Coins.md` | `0a0d32ceb20412e39d98784a134be575ffe98fb304e38adb5d107642adf6d2d2` | `7716ba2557da9e285972fef6e8e5f3a9c2326c0f0fc27a0196476975e08c1580` |
| Add | `Campaigns/Sands of Desolation/Other/Thornwick's Pact Ring.md` | — | `13c160c103e8d82722229c2abd67938532e60282d09256d8abe7c5454c16b051` |
| Add | `Campaigns/Sands of Desolation/Other/Veldrin's Blink Bow.md` | — | `a7d0e72e2dd48caee8a73a8b9db3d9c9ea0c30296495d97170865c6fbe19a296` |
| Replace | `Campaigns/Sands of Desolation/The Party/Phoebe.md` | `a1635164d39266bf1e7f1c05a2b767cbb53eccf734036168d979d23b3e4d92ea` | `7046d4f8eadfde0d2559240906a297a0c8c63265fcc19dbcaf2f410821ecc5ba` |
| Replace | `Campaigns/Sands of Desolation/The Party/Thornwick.md` | `968b96436646b59e3901046029aeb8e00c9b7a29ac45f84a253cede8fefc2f6c` | `cf1aef3e02c029734b3d44874e4a7a1273948ca59829d3060d2f5ae730a3dc1c` |
| Replace | `Campaigns/Sands of Desolation/The Party/Veldrin.md` | `73e98ec8fb2f557ab9b13664eb647eb7fff99880e01e74c4b4157b39a53c11b4` | `9653d64072c810d63c00679b0ca6fe32478d8abc9c898e0ac680a01049ff27ec` |
| Replace | `Reconstruction/Sands of Desolation/Grand Campaign Review/Master Review Register.md` | `23261eacfe71f8ae5efac979fa49455ca27b5bf7ed68f20f6b5207a6a460fa16` | `7624978160a6213e8a14d39cb0dbb51be4aa0e83cd14ef886df810259c49b79a` |
| Replace | `Reconstruction/Sands of Desolation/Grand Campaign Review/Mechanical Continuity Register.md` | `6f8bf8d01737da308916fb9706958b685a1d58603e1add9701d17043e8355a03` | `cf2894073a1d488fde3efe64a5f6be5a859f6ea31c852eb8651f4e6258d090e8` |
| Replace | `Reconstruction/Sands of Desolation/Grand Campaign Review/Review Standards and Scope.md` | `538e1638bcab1f81a2306c59f85d8cbf2931606f41c7b069c18530e1612a6c62` | `32b958337c64473711f1b8a6b18aede57c9d2e33e4881c3d80014fd4241c2cdb` |
| Replace | `Reconstruction/Sands of Desolation/Grand Campaign Review/Stage 5 - Pass 2 Review.md` | `912085ec31ec38e1a5e7006072b58f5ba7a9e64d0686b5020a398e7f7a9503a5` | `23d96e99a18bcaff6da2333434f0afab1711aa90a29fef0c0c95c7cd77f4f29c` |
| Add | `Reconstruction/Sands of Desolation/Grand Campaign Review/Stage 5 - Pass 3 Review.md` | — | `31b3014cb134bc2f260e03396939e93b80168679a567108797ad17c8f822ad37` |
| Add | `Reconstruction/Sands of Desolation/Grand Campaign Review/Stage 5 - Pass 3 Import Manifest.md` | — | Self-reference omitted |

## Static QA

- 22 standardized Item notes with 19 original IDs retained and three new MC IDs. 111 sequential unique stable IDs, 56 reviewed and 55 queued; all 55 campaign Item notes reviewed across Passes 2 and 3.
- Exact optional deck reference text, genuine deck card ledger and campaign history retained; duplicated standard deck rules replaced by a shared guide link. All other original item source/asset targets retained; new wiki links resolve once against the projected vault.
- No original journals, generic references, quests, mysteries, transcripts, source PDFs or templates changed. Owner-side rendering and actual Git checkpoint still require Live Review.
