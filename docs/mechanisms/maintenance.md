# Maintenance marks

One row per mechanism per level, then each file that level was checked against, written by
`maintain.py --mark` when a maintenance finishes; the format is `/maintain`'s, in
`.agents/skills/maintain/MARKS-FORMAT.md`.

| mechanism | level | fingerprint | date | outcome |
|---|---|---|---|---|
| debugging | parts | b189a0ffc1b0c25a10bae78845c398454150787e9f2be72e809aaba40c48c6bb | 2026-12-05 | nothing to change |
| debugging | output | d78c0225bafc6f194ed9d853bd2f1d7b02edbd526376e0acdde679fdb4454bb2 | 2026-12-10 | nothing to change |
| delivery | parts | 4983ca71b539a72fd7760ee87f5b8611ffe2e668604033c3556a1697b88ffc69 | 2026-12-17 | amended |
| delivery | output | 7c2f88043c902202b08322687fe87b22e84f5bb8290bf1f3b3e5778f33e368d2 | 2026-12-17 | amended |
| edge | parts | d58940faf672bc1789b50fd988d7fb2f54ad4269205100e1ff2e96d57ee46e4c | 2026-12-10 | nothing to change |
| edge | output | 1df1b10873d565564bfd43a11f878232da23bacf237e02022458856c96780c0a | 2026-12-10 | amended |
| harness | parts | 009fe0f8b8875fba2ba8856ecbd59aa724e59bc6c610a95a436891347d1868b2 | 2026-12-17 | nothing to change |
| harness | output | f285ac7c11b4da9d4606591a87c4f8b17ab6fa6de1afd967dc9fa784dca9de5f | 2026-12-12 | nothing to change |
| maintain | parts | 19e13a5b8d75cf7e0f276770b1e3a5b7b335e355284c3130b3eac7a212682f30 | 2026-12-10 | amended |
| maintain | output | b621d35fddf1db94db31f0e5dc037e392bf1b165e2d865e377284612a4a1f011 | 2026-12-10 | nothing to change |
| mechanism-shape | parts | a59282714b0fca17777b1ca750ba202a815e9a1864b14e0a73b5e0d8c4a84e4f | 2026-12-10 | nothing to change |
| mechanism-shape | output | 38107138b22e5002e0e532a21c8820aee160b4558b1930730379dc5d86a3eaed | 2026-12-10 | nothing to change |
| pathfinder | parts | 0b0901e626355c620c3d0128b65c9528416fac698daf5906a7aa91d13c9a9eaf | 2026-12-04 | nothing to change |
| pathfinder | output | ece26ab6b73ad2244f18104f02910d79838978e708e027bf52f60707566c6a2f | 2026-12-10 | nothing to change |
| practice | parts | 7b77bf6606de235cbacb38815d10a3eebb6d7c6e90650b34f215712691c313ee | 2026-12-05 | nothing to change |
| practice | output | 80f47d8220d39b9789c825f707d46a2957756434a9f79a33dcf3ccf85ac90109 | 2026-12-10 | nothing to change |
| product | parts | a428ae8063faa11d72f8f301364358d20dcefbfa8a126ba418f15fb97158a6b5 | 2026-12-19 | nothing to change |
| product | output | 329ea69e6870a58721f9f06c9587a74ceb589783dbd440cb1b27dba2dcf91723 | 2026-12-19 | nothing to change |
| questions | parts | ea3628b8437e37a9f99813c8686a33e579aff6d3715ffbddbbf41e52857666c9 | 2026-12-17 | nothing to change |
| questions | output | 1bf93fdab379c4d2939ca238f81fb33c50c6bb4be1e71f7ca7b960e50cc4eb81 | 2026-12-17 | nothing to change |
| session | parts | c230ebab8440b3a79c923318b0aa00bfd921cb7458f314ae2a69ea3f13825a5c | 2026-12-12 | repaired |
| session | output | 3ed3838c44afd363071c07bd60109f3b019fa0e89382315ceb9e44420eb38a2b | 2026-12-12 | nothing to change |
| ticket | parts | aacf2c395b1feb62c2d1c128e21ab79c423e29d5739c7041ec6d3ece2278ba50 | 2026-12-17 | amended |
| ticket | output | 5fc79fae1224a5d09eaae2bcea6377baf1dba8dc7702ad8ad9b5ab09874a2468 | 2026-12-17 | amended |
| * | decisions | 6fe627d7cd8385050f15502a76d5d4601d8f9d23 | 2026-12-18 | nothing to change |

| mechanism | level | file | fingerprint |
|---|---|---|---|
| debugging | parts | .agents/mechanisms/debugging/debugging.rules.md | 40c3c4dd75ee10f140cfda05ce243f94ce925f0b4820e5a7f2df37616be0a90f |
| debugging | parts | .agents/skills/debugging/SKILL.md | f163c27fb3a8330311ed4b9d4f7a1f9b036844a55c94b8bbcbe919c29eab995d |
| debugging | output | .agents/mechanisms/debugging/debugging.md | 58544664011fef3a12906968832a4c1d2d638bd6236c22a65a188ce99b2fe8c7 |
| debugging | output | .agents/mechanisms/debugging/debugging.rules.md | 40c3c4dd75ee10f140cfda05ce243f94ce925f0b4820e5a7f2df37616be0a90f |
| debugging | output | .agents/mechanisms/mechanism-shape/mechanism-shape.md | 12e35118d075ca61c5547d259112301b38807b095f7f8160d4ab027c0270be07 |
| debugging | output | .agents/mechanisms/mechanism-shape/mechanism-shape.rules.md | 265359d6d726005386c68cf36fc9a23558c6246cfa463582908ccece3eb5f7e9 |
| debugging | output | .agents/skills/debugging/SKILL.md | f163c27fb3a8330311ed4b9d4f7a1f9b036844a55c94b8bbcbe919c29eab995d |
| debugging | output | .agents/skills/mechanism/MECHANISM-FORMAT.md | fd234dae8e17cdd05aa9342c7b14ffbfc0d83549780df025e7196abae19d461a |
| debugging | output | .agents/skills/mechanism/SKILL.md | 7f54d937d100f70ae702ed821158d3f847609590df82eb83eb60ccc1e075f9a5 |
| delivery | parts | .agents/scripts/gw/passes.py | 4d559610fd344503b2fa1da3d66710f36c40a504ec67eeacc919382904bdc25e |
| delivery | parts | .agents/scripts/gw/test/test_passes.py | 46104d7b2137346ba84629b75297fe5b9db7da4e7114b722a72233350bc09486 |
| delivery | parts | .agents/skills/implement/SKILL.md | f4612de0ad44d70f8a283b340ce94008f9a6277b650cec8c2b34030707de3b78 |
| delivery | parts | .agents/skills/plan/SKILL.md | fabfb349aa3c7a4370797d8858738996e17764db4e9cb7b2ef30c59e75594a49 |
| delivery | parts | .agents/skills/verify/SKILL.md | 55281d68453b0a39c5a42cec24cec4c96a56f419f873744638dde14e75aa75b9 |
| delivery | output | .agents/mechanisms/delivery/delivery.md | b40308011495d1ac2a865064d659f7c6356b226fabb94ae0b23b13aaf19bf4d8 |
| delivery | output | .agents/mechanisms/mechanism-shape/mechanism-shape.md | 12e35118d075ca61c5547d259112301b38807b095f7f8160d4ab027c0270be07 |
| delivery | output | .agents/mechanisms/mechanism-shape/mechanism-shape.rules.md | 265359d6d726005386c68cf36fc9a23558c6246cfa463582908ccece3eb5f7e9 |
| delivery | output | .agents/skills/implement/SKILL.md | f4612de0ad44d70f8a283b340ce94008f9a6277b650cec8c2b34030707de3b78 |
| delivery | output | .agents/skills/mechanism/MECHANISM-FORMAT.md | fd234dae8e17cdd05aa9342c7b14ffbfc0d83549780df025e7196abae19d461a |
| delivery | output | .agents/skills/mechanism/SKILL.md | 7f54d937d100f70ae702ed821158d3f847609590df82eb83eb60ccc1e075f9a5 |
| delivery | output | .agents/skills/plan/SKILL.md | fabfb349aa3c7a4370797d8858738996e17764db4e9cb7b2ef30c59e75594a49 |
| delivery | output | .agents/skills/verify/SKILL.md | 55281d68453b0a39c5a42cec24cec4c96a56f419f873744638dde14e75aa75b9 |
| edge | parts | .agents/mechanisms/edge/edge.rules.md | b814db62f6b1721bd717b84f5b523a6bf51ad999f5c4609c42632a408d2d414a |
| edge | parts | .agents/scripts/gw/edges.py | 60acca7c371283b1a5188f03401ce0a85011ae713078a54c9a067f42a72dcee7 |
| edge | parts | .agents/scripts/gw/test/test_edges.py | cc2159f598c382d7fe7319f978c9d5a884d3d3a9b1fc083f8b985de7b636addf |
| edge | parts | .agents/skills/edge/EDGE-FORMAT.md | 8d0b08c53f38799e4a02070a4288e32811b2300877087ccbef27d5931523d101 |
| edge | parts | .agents/skills/edge/SKILL.md | f4b4a1a775687f3b8e1a5d489db89b1a691da5ccdd20bd6916fc38300eb9b548 |
| edge | output | .agents/mechanisms/edge/edge.md | b4fc2f7d20f04f7eafdf8a4dac78b3f1d6b94314e46fa05d410eead5942368ea |
| edge | output | .agents/mechanisms/edge/edge.rules.md | b814db62f6b1721bd717b84f5b523a6bf51ad999f5c4609c42632a408d2d414a |
| edge | output | .agents/mechanisms/mechanism-shape/mechanism-shape.md | 12e35118d075ca61c5547d259112301b38807b095f7f8160d4ab027c0270be07 |
| edge | output | .agents/mechanisms/mechanism-shape/mechanism-shape.rules.md | 265359d6d726005386c68cf36fc9a23558c6246cfa463582908ccece3eb5f7e9 |
| edge | output | .agents/skills/edge/EDGE-FORMAT.md | 8d0b08c53f38799e4a02070a4288e32811b2300877087ccbef27d5931523d101 |
| edge | output | .agents/skills/edge/SKILL.md | f4b4a1a775687f3b8e1a5d489db89b1a691da5ccdd20bd6916fc38300eb9b548 |
| edge | output | .agents/skills/mechanism/MECHANISM-FORMAT.md | fd234dae8e17cdd05aa9342c7b14ffbfc0d83549780df025e7196abae19d461a |
| edge | output | .agents/skills/mechanism/SKILL.md | 7f54d937d100f70ae702ed821158d3f847609590df82eb83eb60ccc1e075f9a5 |
| harness | parts | .agents/scripts/gw/before_tool.py | c2d321dd6a10bdd83549ced640d5a69907408da88bebbaaae6c7b376872b4bce |
| harness | parts | .agents/scripts/gw/entry_notice.py | f57c4d5fbd908cae9d01ac0b188abfd8be0b40632f06a75d845a5f294d7e5a34 |
| harness | parts | .agents/scripts/gw/harness.py | 42069bcb4a01d9e31ce16d3ee84746d39e547e980fc9c057f78fd5e03b921f27 |
| harness | parts | .agents/scripts/gw/test/test_before_tool.py | acb2601c830f790eeafdd466f8c71b911f5b230062fff63db4479d06c1152aed |
| harness | parts | .agents/scripts/gw/test/test_entry_notice.py | 4a9f5e4ee3ae6aaba1576b4c9bcefffd60a540369726a4b403446b70daccb57d |
| harness | parts | .agents/scripts/gw/test/test_harness.py | 722888e5ba894bbc96a8d88211c306088337b7da5ee68f587c9623ee69ab2bc8 |
| harness | parts | .agents/skills/harness/MEETING.md | 6735a2f30c0dc9908b37465632d7c4bfe74f7bc6986b670124314ee66a528e0d |
| harness | parts | .agents/skills/harness/SKILL.md | 761e56b979999753d738f486cc3f95444cef5128186473f29d067b98d34cbb69 |
| harness | parts | .agents/skills/harness/ci/.github/workflows/goodwolf.yml | ec0d2eb402c371207de47edd3387e39d281dcc9f748322f51b4bb7a1eb2204b6 |
| harness | parts | .agents/skills/harness/hooks/.claude/settings.json | 090f9c74f4c0190c6104dfebd19a3932088cfbf2d4cf2b8fd4baa2fe73b13c99 |
| harness | parts | AGENTS.md | daf9156d5a22b9960ffc208b345d52cfdef61c22fdef5588a38d387543b126f2 |
| harness | parts | CLAUDE.md | 336cc4fbf19beaada7ccf9986414fa91851a8d7a07dfb3ccbe800a69eed0ab49 |
| harness | output | .agents/mechanisms/harness/harness.md | 49a86ff32c0344871c106ee27acc968c2bf44ea5ffc7b5d14db9f5c9a1339210 |
| harness | output | .agents/mechanisms/mechanism-shape/mechanism-shape.md | 12e35118d075ca61c5547d259112301b38807b095f7f8160d4ab027c0270be07 |
| harness | output | .agents/mechanisms/mechanism-shape/mechanism-shape.rules.md | 265359d6d726005386c68cf36fc9a23558c6246cfa463582908ccece3eb5f7e9 |
| harness | output | .agents/skills/harness/MEETING.md | 6735a2f30c0dc9908b37465632d7c4bfe74f7bc6986b670124314ee66a528e0d |
| harness | output | .agents/skills/harness/SKILL.md | 761e56b979999753d738f486cc3f95444cef5128186473f29d067b98d34cbb69 |
| harness | output | .agents/skills/harness/ci/.github/workflows/goodwolf.yml | ec0d2eb402c371207de47edd3387e39d281dcc9f748322f51b4bb7a1eb2204b6 |
| harness | output | .agents/skills/harness/hooks/.claude/settings.json | 090f9c74f4c0190c6104dfebd19a3932088cfbf2d4cf2b8fd4baa2fe73b13c99 |
| harness | output | .agents/skills/mechanism/MECHANISM-FORMAT.md | fd234dae8e17cdd05aa9342c7b14ffbfc0d83549780df025e7196abae19d461a |
| harness | output | .agents/skills/mechanism/SKILL.md | 7f54d937d100f70ae702ed821158d3f847609590df82eb83eb60ccc1e075f9a5 |
| maintain | parts | .agents/mechanisms/maintain/maintain.rules.md | e256a928a3515d95f728e99398bc4f6d54903d0237698ef2d840a4622e10b14b |
| maintain | parts | .agents/scripts/gw/maintain.py | 2a62a73589be3288fef51cf1658ff481e90c44cfe6f7591b4a923b89159771bb |
| maintain | parts | .agents/scripts/gw/straw_dogs.py | 6e169f0c77bea615f32088f66596f70728ae299f1277eb2863eaa009493e6048 |
| maintain | parts | .agents/scripts/gw/test/test_maintain.py | 2dfe44f293487906d67e0f3472a1f4b278f54d645f3e83b8c6887eb50145ea6c |
| maintain | parts | .agents/scripts/gw/test/test_straw_dogs.py | 6f2421bb9f0836671ab5dd0c6c5ec49ae3a07ee15007f6f83610373a394e79b7 |
| maintain | parts | .agents/skills/maintain/MARKS-FORMAT.md | 2b261eaeae609809b2e66840efb8a5e265895f88c2dae3b177abcfa590461849 |
| maintain | parts | .agents/skills/maintain/SKILL.md | 587aa786df5f3d3ec28217f59f6da0695480f42cf8ffe011698f3b364749b499 |
| maintain | output | .agents/mechanisms/maintain/maintain.md | 6ff5de4ba5225ebdeb71d414987ed1e1c699ce4d1af774ad954ec1e620a6d7d9 |
| maintain | output | .agents/mechanisms/maintain/maintain.rules.md | e256a928a3515d95f728e99398bc4f6d54903d0237698ef2d840a4622e10b14b |
| maintain | output | .agents/mechanisms/mechanism-shape/mechanism-shape.md | 12e35118d075ca61c5547d259112301b38807b095f7f8160d4ab027c0270be07 |
| maintain | output | .agents/mechanisms/mechanism-shape/mechanism-shape.rules.md | 265359d6d726005386c68cf36fc9a23558c6246cfa463582908ccece3eb5f7e9 |
| maintain | output | .agents/skills/maintain/MARKS-FORMAT.md | 2b261eaeae609809b2e66840efb8a5e265895f88c2dae3b177abcfa590461849 |
| maintain | output | .agents/skills/maintain/SKILL.md | 587aa786df5f3d3ec28217f59f6da0695480f42cf8ffe011698f3b364749b499 |
| maintain | output | .agents/skills/mechanism/MECHANISM-FORMAT.md | fd234dae8e17cdd05aa9342c7b14ffbfc0d83549780df025e7196abae19d461a |
| maintain | output | .agents/skills/mechanism/SKILL.md | 7f54d937d100f70ae702ed821158d3f847609590df82eb83eb60ccc1e075f9a5 |
| mechanism-shape | parts | .agents/mechanisms/mechanism-shape/mechanism-shape.rules.md | 265359d6d726005386c68cf36fc9a23558c6246cfa463582908ccece3eb5f7e9 |
| mechanism-shape | parts | .agents/scripts/gw/amendment.py | 7d7faf69e45792edae0c10e28adfb33c4760fc6d722eaa41a1e04190838bc36e |
| mechanism-shape | parts | .agents/scripts/gw/docs_corpus.py | 674b3360f04a556ad067f813ae1438d3d9597515f33c854557aabede72579ee5 |
| mechanism-shape | parts | .agents/scripts/gw/hook.sh | 7b7b184c9565a71167fb59a9dd158d6c63d4460e28b7d6f856328059582fa4bc |
| mechanism-shape | parts | .agents/scripts/gw/inject_rules.py | 5f39b6a1047305adc5ba029a5314a601195c5d51d17c17af8ced3427dd024994 |
| mechanism-shape | parts | .agents/scripts/gw/mechanisms.py | 3b7c08e7fd1e276a2d3e200ca0c99b951408422b91ff2e29b7dc89d72c004fac |
| mechanism-shape | parts | .agents/scripts/gw/personal.py | 20f1603bbec920d4b919d7ee26c976535460f83e1862d5717196b954f9b6dae2 |
| mechanism-shape | parts | .agents/scripts/gw/rule_failures.py | 7ead98b6202a4ce1ff95cede5a0a5eeec244db8651e7cabbe0a4b7a56a101d73 |
| mechanism-shape | parts | .agents/scripts/gw/test/repository.py | 30e2562f8075b0a47cc7b815866469f4aa3622ea2d78351a7816fedd823b993e |
| mechanism-shape | parts | .agents/scripts/gw/test/test_amendment.py | 2633d978ba8ceee67b0590e050cfaaf7025fb3d792198a88e9cca69f351688fb |
| mechanism-shape | parts | .agents/scripts/gw/test/test_hook.py | db644a4dac420e00a94f7beaf71a85785d46f3c734ac0cc9ed1317a4a9326c2c |
| mechanism-shape | parts | .agents/scripts/gw/test/test_inject_rules.py | d22091a39216416c84fab5d70c822f23fba03351933a49ee625f38a752cd4f1e |
| mechanism-shape | parts | .agents/scripts/gw/test/test_mechanisms.py | 7077d1c3f907142364ab3850019d2c2455eb878b6a3af74a949efe61fd1d0818 |
| mechanism-shape | parts | .agents/scripts/gw/test/test_personal.py | 57e4a40ab607a1ba1b9998327410214539b413b72b43a1861db4c3d89e7e32b7 |
| mechanism-shape | parts | .agents/scripts/gw/test/test_repository.py | 61c008b612db93199ef86349eb3a9931479c3c33de1724365f90b293593d0e69 |
| mechanism-shape | parts | .agents/scripts/gw/test/test_rule_failures.py | 227c4ba17ca6166bad8643be666d48c849416d59be9bf1f991470fa5cac1a01e |
| mechanism-shape | parts | .agents/skills/mechanism/MECHANISM-FORMAT.md | fd234dae8e17cdd05aa9342c7b14ffbfc0d83549780df025e7196abae19d461a |
| mechanism-shape | parts | .agents/skills/mechanism/SKILL.md | 7f54d937d100f70ae702ed821158d3f847609590df82eb83eb60ccc1e075f9a5 |
| mechanism-shape | output | .agents/mechanisms/mechanism-shape/mechanism-shape.md | 12e35118d075ca61c5547d259112301b38807b095f7f8160d4ab027c0270be07 |
| mechanism-shape | output | .agents/mechanisms/mechanism-shape/mechanism-shape.rules.md | 265359d6d726005386c68cf36fc9a23558c6246cfa463582908ccece3eb5f7e9 |
| mechanism-shape | output | .agents/skills/mechanism/MECHANISM-FORMAT.md | fd234dae8e17cdd05aa9342c7b14ffbfc0d83549780df025e7196abae19d461a |
| mechanism-shape | output | .agents/skills/mechanism/SKILL.md | 7f54d937d100f70ae702ed821158d3f847609590df82eb83eb60ccc1e075f9a5 |
| pathfinder | parts | .agents/skills/pathfinder/BOARD.md | cdd177439ffeb688431c623d121996f9e0bbe5538fb465a53bf5c4716ba1944b |
| pathfinder | parts | .agents/skills/pathfinder/SKILL.md | 4ce69d8e83069eecbb1601846baf30277a1eff33d2adceae93a03688c5a75d3f |
| pathfinder | output | .agents/mechanisms/mechanism-shape/mechanism-shape.md | 12e35118d075ca61c5547d259112301b38807b095f7f8160d4ab027c0270be07 |
| pathfinder | output | .agents/mechanisms/mechanism-shape/mechanism-shape.rules.md | 265359d6d726005386c68cf36fc9a23558c6246cfa463582908ccece3eb5f7e9 |
| pathfinder | output | .agents/mechanisms/pathfinder/pathfinder.md | daddfb9ac5e0530e1a5b7a1e180a12349ae0cb8b74d8ecd53a0c25e25c3411f8 |
| pathfinder | output | .agents/skills/mechanism/MECHANISM-FORMAT.md | fd234dae8e17cdd05aa9342c7b14ffbfc0d83549780df025e7196abae19d461a |
| pathfinder | output | .agents/skills/mechanism/SKILL.md | 7f54d937d100f70ae702ed821158d3f847609590df82eb83eb60ccc1e075f9a5 |
| pathfinder | output | .agents/skills/pathfinder/BOARD.md | cdd177439ffeb688431c623d121996f9e0bbe5538fb465a53bf5c4716ba1944b |
| pathfinder | output | .agents/skills/pathfinder/SKILL.md | 4ce69d8e83069eecbb1601846baf30277a1eff33d2adceae93a03688c5a75d3f |
| practice | parts | .agents/mechanisms/practice/practice.rules.md | 480bf2a61ca378dc0612c4f296e93bf2115f77b0d2a6eca6eb0f89a0108db687 |
| practice | parts | .agents/skills/improve-comments/SKILL.md | 9cc515e8dc680095847fdc8cef7b8c5158f84a020d1abe1f48ea882fcf1592cc |
| practice | parts | .agents/skills/tdd/SKILL.md | 2bbe54a62d229405ae8033848b62c245111a0a1972da48ffe74b5241f5ce24a7 |
| practice | parts | .agents/skills/tdd/deep-modules.md | f2123700bf953db1740625686c75bdd145efd486357c47c6818c869fee657a32 |
| practice | parts | .agents/skills/tdd/interface-design.md | 764c5ff0e3fa6b4ab7095eb65ccc7201e090baf19fa16051dfdb72c06d27417d |
| practice | parts | .agents/skills/tdd/mocking.md | 3ceb807fdf4a47d6a93d4d9a891e5ba6d362a6247bd08adc451feebfc17361ef |
| practice | parts | .agents/skills/tdd/refactoring.md | 54fced22dd1911b7094c3fe7979b7c1a40d40be307482c4adf7dc0588f27d6cc |
| practice | parts | .agents/skills/tdd/tests.md | e12182f5c4c6a844b7c6ab4b8d2623b642aaaae5460fe58ed087efd4f3d5fb8a |
| practice | output | .agents/mechanisms/mechanism-shape/mechanism-shape.md | 12e35118d075ca61c5547d259112301b38807b095f7f8160d4ab027c0270be07 |
| practice | output | .agents/mechanisms/mechanism-shape/mechanism-shape.rules.md | 265359d6d726005386c68cf36fc9a23558c6246cfa463582908ccece3eb5f7e9 |
| practice | output | .agents/mechanisms/practice/practice.md | 0008795e5ece201753925b49f362c61a00992084fcce37ff32c88571d611f8ec |
| practice | output | .agents/mechanisms/practice/practice.rules.md | 480bf2a61ca378dc0612c4f296e93bf2115f77b0d2a6eca6eb0f89a0108db687 |
| practice | output | .agents/skills/improve-comments/SKILL.md | 9cc515e8dc680095847fdc8cef7b8c5158f84a020d1abe1f48ea882fcf1592cc |
| practice | output | .agents/skills/mechanism/MECHANISM-FORMAT.md | fd234dae8e17cdd05aa9342c7b14ffbfc0d83549780df025e7196abae19d461a |
| practice | output | .agents/skills/mechanism/SKILL.md | 7f54d937d100f70ae702ed821158d3f847609590df82eb83eb60ccc1e075f9a5 |
| practice | output | .agents/skills/tdd/SKILL.md | 2bbe54a62d229405ae8033848b62c245111a0a1972da48ffe74b5241f5ce24a7 |
| practice | output | .agents/skills/tdd/deep-modules.md | f2123700bf953db1740625686c75bdd145efd486357c47c6818c869fee657a32 |
| practice | output | .agents/skills/tdd/interface-design.md | 764c5ff0e3fa6b4ab7095eb65ccc7201e090baf19fa16051dfdb72c06d27417d |
| practice | output | .agents/skills/tdd/mocking.md | 3ceb807fdf4a47d6a93d4d9a891e5ba6d362a6247bd08adc451feebfc17361ef |
| practice | output | .agents/skills/tdd/refactoring.md | 54fced22dd1911b7094c3fe7979b7c1a40d40be307482c4adf7dc0588f27d6cc |
| practice | output | .agents/skills/tdd/tests.md | e12182f5c4c6a844b7c6ab4b8d2623b642aaaae5460fe58ed087efd4f3d5fb8a |
| product | parts | .agents/mechanisms/product/product.rules.md | 2eb225879fba710455931a360a066dd0573076d3c310535fca07af6f728c1a28 |
| product | parts | .agents/scripts/gw/product.py | 561d979f737c7bcfbf2fc166a4c643b3c8d283f7b09fd95c4ed009494d3fbd5b |
| product | parts | .agents/scripts/gw/test/test_product.py | 4db45f661e64dedc79db1cebc8db4fec3d4fcbd6648c02feb7cff814e66ce88d |
| product | parts | .agents/skills/product/PRODUCT-ARRIVAL.md | cc87dcd148863263a5636417f57dcabb6cb2fb90f7e789a9def11e65d54afc56 |
| product | parts | .agents/skills/product/PRODUCT-FORMAT.md | b5f52a3209bab6675176ff5cffacc2ef5fe778b50102c2ff5dc8e0d1b5b8aa2b |
| product | parts | .agents/skills/product/SKILL.md | 2cadff9efabf998e942fe89f2e27374ffdde4324327d6ac46b4b14a25b21ca03 |
| product | output | .agents/mechanisms/mechanism-shape/mechanism-shape.md | 12e35118d075ca61c5547d259112301b38807b095f7f8160d4ab027c0270be07 |
| product | output | .agents/mechanisms/mechanism-shape/mechanism-shape.rules.md | 265359d6d726005386c68cf36fc9a23558c6246cfa463582908ccece3eb5f7e9 |
| product | output | .agents/mechanisms/product/product.md | 5441a16a0eacd4d24dcf2f8f57ff800a35bdd1d503c0a428aeff465ef7069d8e |
| product | output | .agents/mechanisms/product/product.rules.md | 2eb225879fba710455931a360a066dd0573076d3c310535fca07af6f728c1a28 |
| product | output | .agents/skills/mechanism/MECHANISM-FORMAT.md | fd234dae8e17cdd05aa9342c7b14ffbfc0d83549780df025e7196abae19d461a |
| product | output | .agents/skills/mechanism/SKILL.md | 7f54d937d100f70ae702ed821158d3f847609590df82eb83eb60ccc1e075f9a5 |
| product | output | .agents/skills/product/PRODUCT-ARRIVAL.md | cc87dcd148863263a5636417f57dcabb6cb2fb90f7e789a9def11e65d54afc56 |
| product | output | .agents/skills/product/PRODUCT-FORMAT.md | b5f52a3209bab6675176ff5cffacc2ef5fe778b50102c2ff5dc8e0d1b5b8aa2b |
| product | output | .agents/skills/product/SKILL.md | 2cadff9efabf998e942fe89f2e27374ffdde4324327d6ac46b4b14a25b21ca03 |
| questions | parts | .agents/.gitattributes | bd95d1f719ab960c7d638d202a762ab72f356be5be7270623165327a47e28149 |
| questions | parts | .agents/mechanisms/questions/questions.rules.md | 8f758494400946f988e251eae3c9a1d3d6ddd86d0c3ae762c0ef48d9c05f6d56 |
| questions | parts | .agents/scripts/gw/bring_to_form.py | d3117c523c211a5fe05a5082ed5f746639a9bad96af85e7a7ab521648d0dadcf |
| questions | parts | .agents/scripts/gw/migrate_ids.py | 8c3d8c34d0ab3ba31d8c59087606fc0161cccdc6ee47c059e58c5a28a25a5f0f |
| questions | parts | .agents/scripts/gw/questions.py | c32a12e3b8659eddb6e0e83b5f7a597a89e143a5f446c2450e8c359ed955826d |
| questions | parts | .agents/scripts/gw/test/test_bring_to_form.py | 566d7b91e34a9ff9c739ac62b2121a8d54262ee00c8bb54571217f068ed95626 |
| questions | parts | .agents/scripts/gw/test/test_migrate_ids.py | 819b9f865b8f62421a90e809f3a2ff0611b3368283aa039d40ba01b0836e7f7e |
| questions | parts | .agents/scripts/gw/test/test_questions.py | e016a6cc97087480c0566313ab97b0aec44c60c8ceea90cb81c9e8154e7db78a |
| questions | parts | .agents/skills/questions/QUESTION-FORMAT.md | 877d7eae597d2cedd82802c22db679f7c9be553ab3fb8a6ec6e5e4825eb17955 |
| questions | parts | .agents/skills/questions/SKILL.md | f488602d781e449834abd26f46ee3085a3843a35f17ea5325cea560f4be7e8bd |
| questions | parts | .agents/skills/questions/STORE-ARRIVAL.md | d5a88149eaffede34f1b7867f8b7e5c64b061466a6ee7f6938445e40bcd22e05 |
| questions | parts | .agents/skills/questions/hooks/.claude/settings.json | 0e5dfec272d2be8e3c14aff51caed99417c68d9bc289484557160c02f40144dd |
| questions | parts | .agents/skills/questions/hooks/.codex/hooks.json | dee1313d892392fe04424e44608c4f5c7d44f608dbf80cc7822afa43b6f37ca4 |
| questions | parts | .agents/skills/questions/hooks/.cursor/hooks.json | f26fb2ace2e616e7b5902c57a63489fde425ac411a5f54284f30bd67cbc99e6e |
| questions | output | .agents/mechanisms/mechanism-shape/mechanism-shape.md | 12e35118d075ca61c5547d259112301b38807b095f7f8160d4ab027c0270be07 |
| questions | output | .agents/mechanisms/mechanism-shape/mechanism-shape.rules.md | 265359d6d726005386c68cf36fc9a23558c6246cfa463582908ccece3eb5f7e9 |
| questions | output | .agents/mechanisms/questions/questions.md | d71e2d61eaf6a156be02d401183748d784a5ad303969cdca551055b90c4f5913 |
| questions | output | .agents/mechanisms/questions/questions.rules.md | 8f758494400946f988e251eae3c9a1d3d6ddd86d0c3ae762c0ef48d9c05f6d56 |
| questions | output | .agents/skills/mechanism/MECHANISM-FORMAT.md | fd234dae8e17cdd05aa9342c7b14ffbfc0d83549780df025e7196abae19d461a |
| questions | output | .agents/skills/mechanism/SKILL.md | 7f54d937d100f70ae702ed821158d3f847609590df82eb83eb60ccc1e075f9a5 |
| questions | output | .agents/skills/questions/QUESTION-FORMAT.md | 877d7eae597d2cedd82802c22db679f7c9be553ab3fb8a6ec6e5e4825eb17955 |
| questions | output | .agents/skills/questions/SKILL.md | f488602d781e449834abd26f46ee3085a3843a35f17ea5325cea560f4be7e8bd |
| questions | output | .agents/skills/questions/STORE-ARRIVAL.md | d5a88149eaffede34f1b7867f8b7e5c64b061466a6ee7f6938445e40bcd22e05 |
| questions | output | .agents/skills/questions/hooks/.claude/settings.json | 0e5dfec272d2be8e3c14aff51caed99417c68d9bc289484557160c02f40144dd |
| questions | output | .agents/skills/questions/hooks/.codex/hooks.json | dee1313d892392fe04424e44608c4f5c7d44f608dbf80cc7822afa43b6f37ca4 |
| questions | output | .agents/skills/questions/hooks/.cursor/hooks.json | f26fb2ace2e616e7b5902c57a63489fde425ac411a5f54284f30bd67cbc99e6e |
| session | parts | .agents/mechanisms/session/session.rules.md | d5d91a437600e388c689497773ff1b377794bc04a424ef5bf582afd0d345a180 |
| session | parts | .agents/scripts/gw/before_send.py | 5660e2d014b013b45f38ea01f6cffca339e0a217083af07d42fcd431b6657795 |
| session | parts | .agents/scripts/gw/pre_commit.sh | c57d57f185c4ae238c0eb6ab818164984b51d03caee4858d3ccad20bd2349870 |
| session | parts | .agents/scripts/gw/sessions.py | cb2a198792f0547ce7acf7c46835fb795cdc4df8fe24ee4b078058d305e4164b |
| session | parts | .agents/scripts/gw/test/test_before_send.py | f56a188024f8702146b8ad8ec862fc2520011d9876ea0899336087d1dc126fc8 |
| session | parts | .agents/scripts/gw/test/test_pre_commit.py | 8d699dc94a54694b8cf2562f4a844da94d8958ad63afa65ee0402b72492583f7 |
| session | parts | .agents/scripts/gw/test/test_sessions.py | 891103e07764b5555786fc803c413436805e2265429046bb719692b86f5faf4f |
| session | parts | .agents/skills/conclude/SKILL.md | df05f6e2295e1b8f37dd529e8408b56ec767a61c1615895d6381f64553c6b511 |
| session | parts | .agents/skills/recall/MESSAGES.md | 426327e753a795f5b914030165391253cad864d3987891c00ed7dff2438932d4 |
| session | parts | .agents/skills/recall/SKILL.md | 6ff2a6db056af99d73f6fde415c810e68b9720c6551a50e85fd5fc7cc2f239b6 |
| session | output | .agents/mechanisms/mechanism-shape/mechanism-shape.md | 12e35118d075ca61c5547d259112301b38807b095f7f8160d4ab027c0270be07 |
| session | output | .agents/mechanisms/mechanism-shape/mechanism-shape.rules.md | 265359d6d726005386c68cf36fc9a23558c6246cfa463582908ccece3eb5f7e9 |
| session | output | .agents/mechanisms/session/session.md | 2dcf17829fb374c6b17994e271bc1012daf0e47a1724c365b4329411fb24a69f |
| session | output | .agents/mechanisms/session/session.rules.md | d5d91a437600e388c689497773ff1b377794bc04a424ef5bf582afd0d345a180 |
| session | output | .agents/skills/conclude/SKILL.md | df05f6e2295e1b8f37dd529e8408b56ec767a61c1615895d6381f64553c6b511 |
| session | output | .agents/skills/mechanism/MECHANISM-FORMAT.md | fd234dae8e17cdd05aa9342c7b14ffbfc0d83549780df025e7196abae19d461a |
| session | output | .agents/skills/mechanism/SKILL.md | 7f54d937d100f70ae702ed821158d3f847609590df82eb83eb60ccc1e075f9a5 |
| session | output | .agents/skills/recall/MESSAGES.md | 426327e753a795f5b914030165391253cad864d3987891c00ed7dff2438932d4 |
| session | output | .agents/skills/recall/SKILL.md | 6ff2a6db056af99d73f6fde415c810e68b9720c6551a50e85fd5fc7cc2f239b6 |
| ticket | parts | .agents/mechanisms/ticket/ticket.rules.md | bcc50023e0db4a791f30852db05e6eeaba0e8b4a48f1bbcefd03832909e94fc1 |
| ticket | parts | .agents/scripts/gw/move_doc.py | fb12f40efd93672eefa4e4424cd08aa0260c5157abb3d5041f330f073954caea |
| ticket | parts | .agents/scripts/gw/test/test_citations.py | 042499b64ffcf8573e67fbb6b1461f1a458c60cc9badd3dcff692f640b17dd4b |
| ticket | parts | .agents/scripts/gw/test/test_command_line.py | 09262b462449c13ca79a219ecd761cceeb880c8e5dd4dad3bfe0607b7f26bfca |
| ticket | parts | .agents/scripts/gw/test/test_failure_contract.py | 976974818e6e10f6e181eca2fd8765d3ea643afbf93bc157736d961ce0398c99 |
| ticket | parts | .agents/scripts/gw/test/test_paired_close.py | 92d8d5053f1a0538be598100133e00705ae10d783853373610a0acfa39f22945 |
| ticket | parts | .agents/scripts/gw/test/test_refusals.py | 4e4d4b918efe307d36b3489724539cc70edfe20c10e12e0a927425c7cab1970e |
| ticket | parts | .agents/scripts/gw/test/test_tickets.py | f0125ad65acfefdded18ac9abed0e1845c3fc1be18838e517087d32f06eabd15 |
| ticket | parts | .agents/scripts/gw/tickets.py | e23ef4703071d9a920c5efa457814f401a6f487d8ea9464bbb85dd8c549ab6f4 |
| ticket | parts | .agents/skills/ticket/SKILL.md | 1b77982c547642bf80e126b729dd2713ef49f7f8c0e81bce82b3d084c06d856c |
| ticket | parts | .agents/skills/ticket/TICKET-FORMAT.md | 1f7aed9a1765f69691eb7eb57a3cb69701b178242f3cc9c8157873568db29e5b |
| ticket | output | .agents/mechanisms/mechanism-shape/mechanism-shape.md | 12e35118d075ca61c5547d259112301b38807b095f7f8160d4ab027c0270be07 |
| ticket | output | .agents/mechanisms/mechanism-shape/mechanism-shape.rules.md | 265359d6d726005386c68cf36fc9a23558c6246cfa463582908ccece3eb5f7e9 |
| ticket | output | .agents/mechanisms/ticket/ticket.md | 56e3597e33207fabcb6bb7913c21c08a928aa098a1c6fb7f1e2ea127a03ffd9d |
| ticket | output | .agents/mechanisms/ticket/ticket.rules.md | bcc50023e0db4a791f30852db05e6eeaba0e8b4a48f1bbcefd03832909e94fc1 |
| ticket | output | .agents/skills/mechanism/MECHANISM-FORMAT.md | fd234dae8e17cdd05aa9342c7b14ffbfc0d83549780df025e7196abae19d461a |
| ticket | output | .agents/skills/mechanism/SKILL.md | 7f54d937d100f70ae702ed821158d3f847609590df82eb83eb60ccc1e075f9a5 |
| ticket | output | .agents/skills/ticket/SKILL.md | 1b77982c547642bf80e126b729dd2713ef49f7f8c0e81bce82b3d084c06d856c |
| ticket | output | .agents/skills/ticket/TICKET-FORMAT.md | 1f7aed9a1765f69691eb7eb57a3cb69701b178242f3cc9c8157873568db29e5b |
