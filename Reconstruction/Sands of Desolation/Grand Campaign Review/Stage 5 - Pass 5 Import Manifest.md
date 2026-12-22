# Stage 5 — Pass 5 Import Manifest

Import into SOD-Migration vault root after committed Pass 4 overlay. Replace only these relative paths; reconcile independent local edits before overwriting. No deletions or renames; no Production import/merge.

39 files: 32 existing assigned mechanical records plus one existing Diane personal reference correction, four updated review records, one new Pass 5 review, and this manifest. Wasabi's class/subclass/summary metadata is the only substantive metadata update; all other values preserved. Original source files, journals, item notes and general rules are untouched. Prior/new SHA-256:

| Relative path | Prior SHA-256 | Overlay SHA-256 |
| --- | --- | --- |
| `Campaigns/Sands of Desolation/Diane - Character Reference.md` | `de9a85e8075dbc0a36b53b35075aa9aa0fb75d51c977082d8d6bd4deef1b94b9` | `c0be92a8caa599aa31707f93789b2c5a7532138ba73f3147a4eb484604f95680` |
| `Campaigns/Sands of Desolation/Other/Aceso Aid.md` | `b16ef07a46aa8d38a6c9d8e40ad3de369f0c1bee9351f9f15fdc6b0ae40799c9` | `33988d31a4ee395bd25e169a6e369fe136fd96bf5eaa2ecbc5bffa52571df172` |
| `Campaigns/Sands of Desolation/Other/Arthur Morgan.md` | `4b61d3a88c1f547b2ac5c6a94e9d8581a6c0da342dbad982414a35b8b388ad55` | `b3d1f7d147044b079eedfeb564f4fca947c70373856fafc31badd10666e43fe6` |
| `Campaigns/Sands of Desolation/Other/Damien Castellanos.md` | `acbcb20a1c5e80c77e771eec0d0fd590afd37a9a23b77374049b2f62adfa96be` | `aa6d70114ba1364a35a12c373d7bd3af4e1ead88a76a923d43bc536d569d6fd2` |
| `Campaigns/Sands of Desolation/Other/Soren.md` | `baff8c8e58f8eb4209579316a044119f0dbcb3849d8a0c10f152542c1fa8f8f3` | `c82a1a678acdc45c41eb403a0150aae2b2a004fd88f113810b75a924d89434f2` |
| `Campaigns/Sands of Desolation/The Party/Amorpha.md` | `3df5c4c0f2c037453e8ad4d155f3ac7f44b4c92ef7b28c6af0e4bae936ffa747` | `10f62cf3c8dac9926bfdecb080e4043ab405261b9a8d971d1e677b5c611bc616` |
| `Campaigns/Sands of Desolation/The Party/BearCrest.md` | `cce25785045ab31311f98334409c578ad9dfa761abff0a229d66c99fd3925f36` | `209012d75c03736378f00a512133acc6bdfb73d022f99a30eca7d289e26d1f22` |
| `Campaigns/Sands of Desolation/The Party/Cain.md` | `77a0a6979322653387caa5e66931bc3b7c42b5152ffddffee1dca913cbf3669c` | `b98980a8a5ae1651d053630effc57b01c3fce122e5d1db7df2408ec632ffdd41` |
| `Campaigns/Sands of Desolation/The Party/Caspian.md` | `32cd582209ea61e3c411f02f2249c9d63d8ad486db2a8ba4f34a9c29d6bf1592` | `2bc9ef81a1d6ecc08c32c105426a86671e17b6e657d0a94ae5dc2113e956e2e5` |
| `Campaigns/Sands of Desolation/The Party/Falatir.md` | `3fd6e254ab590606d54e4b74f8fd0a962426df18c2c999ed6b56fa53bb78f5db` | `9c63cdaec6a044178a1aa451b6b74af3ed0216d4e37aa15422f15ba05db2bd35` |
| `Campaigns/Sands of Desolation/The Party/Goose.md` | `07de8c87a946f64c53f38f9e9996ce68cadf977ca70603e8a4ef13fa0ccfbe0b` | `b425d012fb425e724aaa2a104fb7121a0272123932a5ef6642a0739bb0a19ea3` |
| `Campaigns/Sands of Desolation/The Party/Isabelle.md` | `2a91f1ec59a0a05977a603e2d7fe768b48d172203210df50df6ee5c365fbf7ac` | `fda16af4da91dc2a8f335e3539e6e2d0ccc72323818abfff79ef9f2f99ede52e` |
| `Campaigns/Sands of Desolation/The Party/Jimminey.md` | `a1817cb3e026aa1d8b8e61e25f2c365bb18d90d1a2c8c9e57abb2b8b8f6f58be` | `624614e15cad26476bc2e675ac5d5410bc5446b0ff5fc3dc74b02e6320c8b43d` |
| `Campaigns/Sands of Desolation/The Party/Jingles.md` | `14def03518a666357260b8bc107d4fcda7555c4e16ea823686fbddd76128220b` | `857c49200e4961f58becf1d27a01fdd4991413c237e963e1c03894c192caf3cd` |
| `Campaigns/Sands of Desolation/The Party/Kona Threeman.md` | `72a27635d9d76aa90d9f6cd0f21cd02f55936b2f71067824e92d766f0556252f` | `cb185c9655e285bcd38aa3a495ce5e6ac29f1cb97db5cb023d03447013eb6944` |
| `Campaigns/Sands of Desolation/The Party/Krieg.md` | `2a870010eda0e97293b077e5b463b915b664eef77258372ccde4a9310e90e103` | `3711a6fb19154ba597adab45a204cccaaff91de294b00e12742bbcf3c1d57a57` |
| `Campaigns/Sands of Desolation/The Party/Linus Lightfoot.md` | `7d73649a0558be4ffbc98ff8379ba62a54f87c70b82e7b967e3f3650612692bd` | `a01839fabe6fd9889ad600c9f17f2b74ffd045208262c896f3be4d45e993fae0` |
| `Campaigns/Sands of Desolation/The Party/Mirage.md` | `9c010f5d0d8370bf944cb32a785c4ae0c5f3e17300972d00d05587861f0e3933` | `d2523d61e9bdcc732152916bd30d8b18283cef97f6b80e5884fcb5fde42f8087` |
| `Campaigns/Sands of Desolation/The Party/Noisy Owlbear.md` | `d68fb4a6c3d17340b537d132a22953a49f060e17cf3931ddcc51173d083c6bd2` | `b87daec3d65634e3fe96d80035d645728c8df64505faae506596a978832128b5` |
| `Campaigns/Sands of Desolation/The Party/Shared Body.md` | `118409e73746aa0413b6488e3578fd418f6df6dfd0d90d847b56d77640709ee6` | `8261fe843860b0659a4b8477996972de4460850564d726e490d64d02096afbaa` |
| `Campaigns/Sands of Desolation/The Party/Wasabi Meowgi.md` | `412cc033ccde92a66f07dde2e8a08f7dff99b1183e199da8191a6b435dd4d094` | `5268df9df6e4875df4ff5dc0632a8f7b4bf63ac2318c769352a1ff7fd1fe778d` |
| `Reconstruction/Sands of Desolation/Grand Campaign Review/Master Review Register.md` | `c47ef2106526b97cc40fb4bb951907fdd8ac29563d45dc8b5d38e8e6a7705c82` | `ba58b953567ad33adcae9a10a48b5654ee855ffffbb46718233e75b1bc764a3a` |
| `Reconstruction/Sands of Desolation/Grand Campaign Review/Mechanical Continuity Register.md` | `0d0594fdc5610c11c453fb363bb94c6729c68f43572b257fe05b60903d873a03` | `749add8de9882c0dcf849a34004a1fdd8c84fdd7f749cef7dde658ebc3e901d6` |
| `Reconstruction/Sands of Desolation/Grand Campaign Review/Review Standards and Scope.md` | `66b32f764cca217ecba10c18960129b709d9ac1c901ceefaf7655930f79cc0e1` | `c66aeff318f66678e100894d7473361c74a3cd3f8326b5d0b1f32ba7b55a748d` |
| `Reconstruction/Sands of Desolation/Grand Campaign Review/Stage 5 - Pass 4 Review.md` | `50f78112a94e6d099a32546eac023e94759492737093ec099acc2b74018ff70d` | `78127e0cd49a7b7a324b8c6751578633c4dd8c62a3bb1c1542966cfb60cca5df` |
| `Reconstruction/Sands of Desolation/Grand Campaign Review/Stage 5 - Pass 5 Review.md` | New | `8492e058ec5f4cb4be92db8d9d9e875dddfb86740180ab772bfee7f27169f6a9` |
| `Worlds/Astodan/People/Blinky.md` | `c9fb0cbd2534ab382610c02b55831787c2cb8e09df88ad5b9b314257c5508222` | `04b1959282c1bf5cba6a53d42d92459fedf1f28a537ae33b57dc1266651cc586` |
| `Worlds/Astodan/People/Boofie.md` | `6a5265169383707b1e9034db968fe3fcefb0dc03640f04d42d7f0577c88152c0` | `9c0b228cf188866e4d4d435b8a6934fb093d41f3eabd3bf06337f221e2098159` |
| `Worlds/Astodan/People/Buster.md` | `de1a4286fd8854a660c0d91635e6d7a839bf64eeb0de0702c77dc7a389dc7eab` | `d75ba53dcc9f02eae6f484e6566fc56859287da18e9a9ab6131e0e8c6b7f7a2b` |
| `Worlds/Astodan/People/Dawn.md` | `904035ec63f2b06207ca28686fc7e46aa32ea6b363818417799b33f2e862f5fa` | `80b4a532290293c797bd590b29639928162a6a5df00a32ce419a39a4d9df28ec` |
| `Worlds/Astodan/People/Dusk.md` | `0913328bbf880267b894b47927a027ad25b63dafd634fb3e43fb6ab5e7e59a1e` | `3c73dd66593ead54b92f857d9695070a8287360236b5bcc042e8aef958c2268f` |
| `Worlds/Astodan/People/Gork.md` | `b62d7d938f8382295c25b6a5d0b48d604ef05e153b105eefbfb21c9155d21114` | `fb5a266566b40c570ea8f336497ec531007326856e3e9c78e7fe45dffa3bf931` |
| `Worlds/Astodan/People/Jonks Jr.md` | `5944513a615c9188ddb1f12803e3ee3a8612128aa8a95ea514d9c70d69615a0d` | `715c9c7657e807d41d5b4a0585c4ae476d70522813549e4bb3af4a771c329757` |
| `Worlds/Astodan/People/Leshy.md` | `045eea73b50811c3641b55165b0c50d29098bbed2a68d09c14b1469afd382e9e` | `da5e20b950d3330fb000f6b63b32fccf7d221b20761eb5a7adc277d625de7f4f` |
| `Worlds/Astodan/People/Quoth.md` | `6c9f1afbf1b7214d761c87429fe4c0c0c31b88fb53ffdc5eeacaeb71695aeab0` | `9fa8bbad383cfacdb6ccbd0cebed32f3e945f443091d11e28bbe209d82dc34fe` |
| `Worlds/Astodan/People/Sherlock Bones.md` | `230e89e604f6693f4b8f776ebf81e1de47be080b3866ee129a1c866f73eda778` | `73d9e25fb627009c4826eb9016ca9301180aafda872c01c5a69458b1c9b3eee6` |
| `Worlds/Astodan/People/Slick.md` | `94808d1a8506d6471b59b870f94155018227b3489aa87abb5c7281170778fa4c` | `e7f2ee0ea1d79d29de449114ca947b82f6c522b714b49bd6b4b82cabdb74bed0` |
| `Worlds/Astodan/People/Sprout.md` | `12a2dfce2852655ba7dc204b7441ba41dc5004e56a301c9301ab77510c0569cf` | `43080be6fe38111cfae4d44287277d070dcf2c26363d1b4be18bbfac2df52193` |
| `Reconstruction/Sands of Desolation/Grand Campaign Review/Stage 5 - Pass 5 Import Manifest.md` | New | Self-reference omitted |
