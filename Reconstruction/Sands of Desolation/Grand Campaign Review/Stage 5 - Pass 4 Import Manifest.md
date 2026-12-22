# Stage 5 — Pass 4 Import Manifest

Import into the SOD-Migration vault root after the final Pass 3 attunement overlay (owner confirmed committed). Replace only these relative paths; reconcile any independent edits before overwriting. No deletions or renames. Do not apply this overlay to Production; preserve Production's separately dated live changes for integration.

23 files: 13 existing PC profiles, three existing personal references, five updated review records, one new Pass 4 review and this manifest. Only the 16 character records receive substantive mechanical edits; all original frontmatter values and pre-Additional Details narrative content preserved exactly. No item/template changes. SHA-256 for each old and new file:

| Relative path | Prior SHA-256 | Overlay SHA-256 |
| --- | --- | --- |
| `Campaigns/Sands of Desolation/Diane - Character Reference.md` | `4e7ca8a1a171b69494149cc277a4911d9a690019b4fd361e6c53d1a77e82b55a` | `de9a85e8075dbc0a36b53b35075aa9aa0fb75d51c977082d8d6bd4deef1b94b9` |
| `Campaigns/Sands of Desolation/The Party/Aldren.md` | `1830929a694f4b244ddf7511387d6c280b2ca811e6709bf9e7fe5aa3dde93e94` | `350b6f712baab850239acf46cdfeb218dd98d4320f5bf5a9b59dbd0c7f861955` |
| `Campaigns/Sands of Desolation/The Party/Diane.md` | `b299d1275522b4015f2bab704c4850be13c697ff016cb301895f0f744f721d17` | `8d4afbb70116e254be2e2ca6bda03d454d6ee8cf955c3c574c412a8e6e19abc5` |
| `Campaigns/Sands of Desolation/The Party/Grayson.md` | `3d673e5fabd1e7d6255811056c7c0d21e0ac76db91cc236544b43606095fb225` | `283ac5e42086b280b11bf3a9a41524be6b5190b1b748d6be6851c54c10a16107` |
| `Campaigns/Sands of Desolation/The Party/Hisirdoux.md` | `b73ec7bb11533bd9e638098b28e639ad6610435ea660845a6633ff3b0dc1df0f` | `844a88ddfe942e4fb3f82fbdbff1c3b16b8d3a5bd5bf2acaa30df8c42dc03fe9` |
| `Campaigns/Sands of Desolation/The Party/Jonks.md` | `4a7939a0ad1ac38cbbed36f90e8f1294205d20b66fa6a156ebb7066fce30457b` | `f210c99d30816d767d46e894a89ecf6921e3fc4ea06ecb18ae6a71e2da27f19e` |
| `Campaigns/Sands of Desolation/The Party/Ozzy.md` | `59beab4fb33205521cd9ae3ba77634b74e850e0d5c17e61bbf20337c4e9ded53` | `4dcd305f66d7f4134c5f0a67fe496ebb1a06b8d8981deaec95e2f84ddff26879` |
| `Campaigns/Sands of Desolation/The Party/Phoebe.md` | `7046d4f8eadfde0d2559240906a297a0c8c63265fcc19dbcaf2f410821ecc5ba` | `b397911cf4d8dbb36aed3deb2db10d921dd52ab498b1373b072c602134bb410c` |
| `Campaigns/Sands of Desolation/The Party/Qhira.md` | `8f494c84a36b48feb1e6bd9ca0cd3ad57958c4aad80591ad251532b824770e61` | `ed00e5c997fa0797ccaf543fa92c159773b2c3a1d8e51a975390c4966acfd03c` |
| `Campaigns/Sands of Desolation/The Party/Thornwick.md` | `cf1aef3e02c029734b3d44874e4a7a1273948ca59829d3060d2f5ae730a3dc1c` | `9a850b208aad8cb0f77cfa296d83541b018688885f1bb4d5a243599cf0c2f093` |
| `Campaigns/Sands of Desolation/The Party/Veldrin.md` | `9653d64072c810d63c00679b0ca6fe32478d8abc9c898e0ac680a01049ff27ec` | `217b057bfafe84f4c1222496f0f23eee8908d677f8801fcb871419ece75275f1` |
| `Campaigns/Sands of Desolation/The Party/Waffles.md` | `80404b5a78d139b0d9f897c02fca40f11c4d5673f0ecf8bc978c73b2dfe7b874` | `c7ce64195584f0d157d20581c8e4e14455b25eb0814ad559e9cae2bd89181a3e` |
| `Campaigns/Sands of Desolation/The Party/Weary.md` | `4d9f8181e2d9375ff32786531b4f26daed54f17535ffbf8f4a7a822d89685de2` | `537feea22f5849f89512d996e64197f999a5aa3b00873b09becebab21f522faf` |
| `Campaigns/Sands of Desolation/The Party/Wynn.md` | `1aabdd60234cb66ff1a4515a5a28c656c382032e0235cf5bce0139aa39a9ae9f` | `52ce7da3d76bd97ad048ccf14ecc1c612a783c10affd50d158fd072e4b02ccb5` |
| `Campaigns/Sands of Desolation/Waffles - Character Reference.md` | `bbe04c270410f776cd35cd344dd8922bf92b154693bbc227d2beaf0fdbe88d4e` | `ec35aa5910b899f6507061ac304f413c0bd5624cba41d7c8db682ad6942204b9` |
| `Campaigns/Sands of Desolation/Weary - Character Reference.md` | `887181c5b02a443ec0cdc9b433150660490e52e004e09190219d9298ff8855ed` | `a8d938db9b1938ba2bbfc9777c8f952988b059bfbb3c93ba71c63cb00f900e08` |
| `Reconstruction/Sands of Desolation/Grand Campaign Review/Master Review Register.md` | `51d53d36be3fcf9121815e2b919f50c020c29c3cf2f68351b683a86263fd836b` | `c47ef2106526b97cc40fb4bb951907fdd8ac29563d45dc8b5d38e8e6a7705c82` |
| `Reconstruction/Sands of Desolation/Grand Campaign Review/Mechanical Continuity Register.md` | `8298b7e5ecac9dce43f40af16d38dc5f2e9d8dd5ad20aa089a1bf97ed57fa7b3` | `0d0594fdc5610c11c453fb363bb94c6729c68f43572b257fe05b60903d873a03` |
| `Reconstruction/Sands of Desolation/Grand Campaign Review/Review Standards and Scope.md` | `1eacfb29c254fa23969e7677bacdc35e5bd3e5a3694ad49ce58215cee45acbc8` | `66b32f764cca217ecba10c18960129b709d9ac1c901ceefaf7655930f79cc0e1` |
| `Reconstruction/Sands of Desolation/Grand Campaign Review/Stage 5 - Pass 3 Attunement Follow-Up.md` | `a2f89be056a2521b763ab5d7107522658d3912c599af4101d9819f1c6910169c` | `bd68098b6786827068486a6617e8c77090fcbab7630b00b9e2471de9ad7d8b26` |
| `Reconstruction/Sands of Desolation/Grand Campaign Review/Stage 5 - Pass 3 Review.md` | `76441d0ef3774a22c60cb2dd04bd1aa84530a814a4c01f6e2aa0be5c28aa0cdf` | `a0c7055060cacaa92c016958cd2654ce97801120307164bba2c67874c8ee09ec` |
| `Reconstruction/Sands of Desolation/Grand Campaign Review/Stage 5 - Pass 4 Review.md` | New | `50f78112a94e6d099a32546eac023e94759492737093ec099acc2b74018ff70d` |
| `Reconstruction/Sands of Desolation/Grand Campaign Review/Stage 5 - Pass 4 Import Manifest.md` | New | Self-reference omitted |
