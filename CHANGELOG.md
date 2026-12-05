## [v16.0.0](https://github.com/getdevopspro/github-actions/compare/v15.1.0..v16.0.0) - 2026-12-05

### Features

- _(release)_ [**breaking**] Rename publish-prepared-release to prepared-release-publish ([`4573a4a`](https://github.com/getdevopspro/github-actions/commit/4573a4a8557bb1dd674224068035fe578580d35b))

## [v15.1.0](https://github.com/getdevopspro/github-actions/compare/v15.0.0..v15.1.0) - 2026-12-04

### Features

- _(release)_ Tag images with the branch only after the release is pushed ([`c436dcc`](https://github.com/getdevopspro/github-actions/commit/c436dcc45d43bba6a9b1a4289078c736c029e0ca))

### Bug Fixes

- _(changelog)_ Link each release to the previous tag of its branch ([`1ffc6c8`](https://github.com/getdevopspro/github-actions/commit/1ffc6c8df30116e23c4e1a5a1d3c0da107f42bfa))
- _(build)_ Label prepared release images with the release version ([`74d45fe`](https://github.com/getdevopspro/github-actions/commit/74d45fe060868aab17581d449d253c447735a933))

## [v15.0.0](https://github.com/getdevopspro/github-actions/compare/v14.0.0..v15.0.0) - 2026-12-04

### Features

- _(release)_ Add actions to prepare, publish and check a release ([`b6ad77a`](https://github.com/getdevopspro/github-actions/commit/b6ad77a8cf251d77c39a68c18d3c64bdccb2a0b3))
- _(release)_ Publish a release that the Build workflow prepared ([`f03593b`](https://github.com/getdevopspro/github-actions/commit/f03593bd18f596d018bfd4fb088e401b774db461))
- _(build)_ Prepare the release commit before the build ([`c8d744d`](https://github.com/getdevopspro/github-actions/commit/c8d744db7f0a7ac9a7e75d6ae79da25d5dfa93a9))
- _(release)_ [**breaking**] Require a prepared release to promote images ([`4add887`](https://github.com/getdevopspro/github-actions/commit/4add887692eea74ec7cc8341c8adf2628256fd2b))

### Bug Fixes

- _(release)_ Stop git-state at the first failed command ([`c7f575a`](https://github.com/getdevopspro/github-actions/commit/c7f575a2877156563fcd7b568f8d87d5802e2029))

### Documentation

- Describe prepared releases and how to continue a stopped one ([`36c8ae5`](https://github.com/getdevopspro/github-actions/commit/36c8ae526945e17c4889341645968c9383a5da46))

## [v14.0.0](https://github.com/getdevopspro/github-actions/compare/v13.3.0..v14.0.0) - 2026-12-02

### Features

- _(sentry-release)_ [**breaking**] Register the release name the build produced ([`04f03a4`](https://github.com/getdevopspro/github-actions/commit/04f03a4f3bb209df8365f5e1d5f94766798a4e93))
- _(sentry-release)_ Accept every release name Sentry accepts ([`c37a9ad`](https://github.com/getdevopspro/github-actions/commit/c37a9ad4e70f4843a1fb589702196475e0906698))

## [v13.3.0](https://github.com/getdevopspro/github-actions/compare/v13.2.0..v13.3.0) - 2026-12-02

### Features

- _(sentry-release)_ Register a Sentry release and its commits ([`8b1cf45`](https://github.com/getdevopspro/github-actions/commit/8b1cf4567b771f9a20883bae39a7d15377cfdffa))

## [v13.2.0](https://github.com/getdevopspro/github-actions/compare/v13.1.0..v13.2.0) - 2026-11-27

### Features

- _(build)_ Bound each pre/post command with timeout-minutes ([`72ed4a4`](https://github.com/getdevopspro/github-actions/commit/72ed4a4753e1487ed85a49d86677db1ae2fe0ecd))

## [v13.1.0](https://github.com/getdevopspro/github-actions/compare/v13.0.0..v13.1.0) - 2026-11-25

### Features

- _(build)_ Name the Sentry release and pass it to the image build ([`c721bdd`](https://github.com/getdevopspro/github-actions/commit/c721bdd47da1b153e0c95231ea335d4a3d787b7a))

## [v13.0.0](https://github.com/getdevopspro/github-actions/compare/v12.0.3..v13.0.0) - 2026-10-29

### Bug Fixes

- _(pr-create)_ Run the pull request step on Node 24 ([`b5c4ca7`](https://github.com/getdevopspro/github-actions/commit/b5c4ca7cb58b2e303252d9e0e905b4f2c02fea15))
- _(golangci-lint)_ [**breaking**] Run the lint job on Node 24 ([`d1ca147`](https://github.com/getdevopspro/github-actions/commit/d1ca147fbab51feda6f67c396b7be3a14f405d55))

## [v12.0.3](https://github.com/getdevopspro/github-actions/compare/v12.0.2..v12.0.3) - 2026-10-27

### Bug Fixes

- _(pr-create)_ Run the deploy key step on Node 24 ([`5a0ccda`](https://github.com/getdevopspro/github-actions/commit/5a0ccdad3422eb67c3a5e3575b2c9c7bb9149172))

## [v12.0.2](https://github.com/getdevopspro/github-actions/compare/v12.0.1..v12.0.2) - 2026-10-17

### Bug Fixes

- _(release)_ Update version references in every README ([`b625241`](https://github.com/getdevopspro/github-actions/commit/b625241e6c9c3397fb7111c3ef3d9296a0b94d8f))

## [v12.0.1](https://github.com/getdevopspro/github-actions/compare/v12.0.0..v12.0.1) - 2026-10-17

### Bug Fixes

- _(release)_ Export the checked-out commit as commit-sha ([`ae29bf8`](https://github.com/getdevopspro/github-actions/commit/ae29bf8cf2edabf0737ba42a6691dce9515377ec))
- _(version-file)_ Pass the version-file input from both workflows ([`8e1f9ee`](https://github.com/getdevopspro/github-actions/commit/8e1f9eed7eb6e8ac6634e1cf2e75b943cbead0b3))
- _(release)_ Use version-tag-prefix for the tag git-push creates ([`22bcc2f`](https://github.com/getdevopspro/github-actions/commit/22bcc2fba14f6cad1d2dc1fd9446288f85d04e9b))

## [v12.0.0](https://github.com/getdevopspro/github-actions/compare/v11.1.0..v12.0.0) - 2026-10-17

### Features

- _(build)_ Add merge or head checkout for pull requests ([`3af0639`](https://github.com/getdevopspro/github-actions/commit/3af0639dca065971cb481fca66aa169e5c296b69))
- _(build)_ Pass the built commit to step commands ([`a5750da`](https://github.com/getdevopspro/github-actions/commit/a5750da6d43da3050c3ed37813a7e9be3e1eaaa1))
- _(all-green)_ Make the evaluated checks configurable ([`d160d1c`](https://github.com/getdevopspro/github-actions/commit/d160d1cce563a5472f39fc116e581812589423a4))

### Bug Fixes

- _(build)_ [**breaking**] Tag and label PR images with the commit actually built ([`4bb6ee2`](https://github.com/getdevopspro/github-actions/commit/4bb6ee253af3d61915302bee5f20965c35262e19))

### Documentation

- _(agents)_ Organize instruction indexes ([`e5f42ef`](https://github.com/getdevopspro/github-actions/commit/e5f42eff49ddc2026aa939ed4e765e8e3c8759c9))
- _(agents)_ Remove shared context imports ([`d1a68b6`](https://github.com/getdevopspro/github-actions/commit/d1a68b686337529b993f9aca1187e1465ad148d4))

## [v11.1.0](https://github.com/getdevopspro/github-actions/compare/v11.0.2..v11.1.0) - 2026-09-25

### Features

- _(version-file)_ Add Ansible collection version updates ([`6e50609`](https://github.com/getdevopspro/github-actions/commit/6e50609bdb9ea220f9d85ca62f727fbbc2ee3a83))

## [v11.0.2](https://github.com/getdevopspro/github-actions/compare/v11.0.1..v11.0.2) - 2026-09-24

### Bug Fixes

- _(report)_ Preserve lint severity and separate baseline metadata ([`ad9c144`](https://github.com/getdevopspro/github-actions/commit/ad9c14435fb82bb7d94bb0d25d0dfafa3aaeb43f))

## [v11.0.1](https://github.com/getdevopspro/github-actions/compare/v11.0.0..v11.0.1) - 2026-09-24

### Bug Fixes

- _(report)_ Clarify lint and coverage summaries ([`22ecf26`](https://github.com/getdevopspro/github-actions/commit/22ecf262784bafc3ca88b170332a42a12d139e3c))

## [v11.0.0](https://github.com/getdevopspro/github-actions/compare/v10.0.3..v11.0.0) - 2026-09-24

### Refactor

- _(build)_ [**breaking**] Split report preparation and publishing ([`7890e5a`](https://github.com/getdevopspro/github-actions/commit/7890e5a6115940b6864e52a4ddee27a73971e0d4))

## [v10.0.3](https://github.com/getdevopspro/github-actions/compare/v10.0.2..v10.0.3) - 2026-09-24

### Bug Fixes

- _(build)_ Name pre and post jobs consistently ([`f184b01`](https://github.com/getdevopspro/github-actions/commit/f184b0132d9fe24d92dd266484ecdaf21a499d6c))

## [v10.0.2](https://github.com/getdevopspro/github-actions/compare/v10.0.1..v10.0.2) - 2026-09-24

### Refactor

- _(build)_ Retrieve baselines in Prepare ([`257fe64`](https://github.com/getdevopspro/github-actions/commit/257fe641774de4563eb90748ad23d507515136c5))

## [v10.0.1](https://github.com/getdevopspro/github-actions/compare/v10.0.0..v10.0.1) - 2026-09-24

### Bug Fixes

- _(baseline)_ Preserve lookup output in github-script ([`bf6c062`](https://github.com/getdevopspro/github-actions/commit/bf6c062468091a88832659c5f808062d9181248e))

## [v10.0.0](https://github.com/getdevopspro/github-actions/compare/v9.1.0..v10.0.0) - 2026-09-23

### Bug Fixes

- _(build-report)_ Separate coverage and clarify empty-test warnings ([`97853e1`](https://github.com/getdevopspro/github-actions/commit/97853e1ba4dce37a5cea9fb0ede7885fbf22fefb))

### Refactor

- _(build)_ [**breaking**] Separate baseline lookup from reporting ([`7b8c1ed`](https://github.com/getdevopspro/github-actions/commit/7b8c1ed64b4d16f552a771efb23296b94b318c6b))
- _(ci)_ Use self-repository references ([`eac9407`](https://github.com/getdevopspro/github-actions/commit/eac9407005f4ec61a4d026ac7fae4c24bf23a51d))

## [v9.1.0](https://github.com/getdevopspro/github-actions/compare/v9.0.0..v9.1.0) - 2026-09-23

### Features

- _(build-report)_ Group reports by workflow steps ([`977b007`](https://github.com/getdevopspro/github-actions/commit/977b00780553c303ef4be11fa6abcbef6adb5747))

## [v9.0.0](https://github.com/getdevopspro/github-actions/compare/v8.5.1..v9.0.0) - 2026-09-23

### Features

- _(release)_ [**breaking**] Add optional CalVer versioning ([`853961f`](https://github.com/getdevopspro/github-actions/commit/853961f63bf1a105f16a34642a2b6facef01dc3a))
- _(build)_ Add configurable persistent cache mounts ([`44737de`](https://github.com/getdevopspro/github-actions/commit/44737def5756490d219ccc49d9053dce227273a8))
- _(build)_ [**breaking**] Skip QEMU setup for native builds ([`b48b064`](https://github.com/getdevopspro/github-actions/commit/b48b06441f266f920f8528e0a11351475884c4be))
- _(build)_ Add optional build reports ([`62ea20b`](https://github.com/getdevopspro/github-actions/commit/62ea20bafe077a02e0f9794580f4f3a582496f91))

### Bug Fixes

- _(version)_ Use correct name for input ([`1eae17a`](https://github.com/getdevopspro/github-actions/commit/1eae17a366e210165d6f13d4ac85d8395749cb4d))
- _(changelog)_ Initialize history separately from release notes ([`f4673b5`](https://github.com/getdevopspro/github-actions/commit/f4673b5dbd55682a353fe6f2fffc94d6a10a3d26))
- _(build)_ Isolate Bake caches by target and platform ([`68cfdaf`](https://github.com/getdevopspro/github-actions/commit/68cfdafd71541a01d8564eb32ac6478b5f661335))

### Testing

- _(build)_ Read structured cache progress events ([`a8696b0`](https://github.com/getdevopspro/github-actions/commit/a8696b07f936821fcdd7d364d4a89c24a268a7ff))

## [v8.5.1](https://github.com/getdevopspro/github-actions/compare/v8.5.0..v8.5.1) - 2026-07-08

### Bug Fixes

- _(buildx-bake)_ Verify hydrated LFS source before builds ([`aadcbaf`](https://github.com/getdevopspro/github-actions/commit/aadcbafa1902daec41c22b85d9fe0fca5be3b8a3))

## [v8.5.0](https://github.com/getdevopspro/github-actions/compare/v8.4.0..v8.5.0) - 2026-07-06

### Features

- _(workflows)_ Enable build checkout lfs by default ([`8f60633`](https://github.com/getdevopspro/github-actions/commit/8f6063334d2999a7d8527f24dbec79017c63c81c))

## [v8.4.0](https://github.com/getdevopspro/github-actions/compare/v8.3.14..v8.4.0) - 2026-07-03

### Features

- _(buildx-bake)_ Add optional Docker and Compose setup versions ([`2eea79e`](https://github.com/getdevopspro/github-actions/commit/2eea79e9900a1a59c6dc3a42d6cea495938c64e3))
- _(buildx-bake)_ Add Docker and Compose setup passthroughs ([`abda965`](https://github.com/getdevopspro/github-actions/commit/abda965f4e8ef068e9bdb0ac3f3703d9cf8042e7))
- _(build)_ Support Docker versions in pre and post jobs ([`65aec6c`](https://github.com/getdevopspro/github-actions/commit/65aec6c9a4515a4200c05872ec14d158c9800f1d))

## [v8.3.14](https://github.com/getdevopspro/github-actions/compare/v8.3.13..v8.3.14) - 2026-06-26

### Bug Fixes

- _(build)_ Use PR head SHA for image metadata tags ([`91758ca`](https://github.com/getdevopspro/github-actions/commit/91758ca675f24fc49d0b1dbdc33b4586c8e1f2d1))

## [v8.3.13](https://github.com/getdevopspro/github-actions/compare/v8.3.12..v8.3.13) - 2026-06-19

### Miscellaneous Tasks

- Bump github action version ([`06c47c3`](https://github.com/getdevopspro/github-actions/commit/06c47c32d3b720d28138841dde790fbd0520f4a5))

## [v8.3.12](https://github.com/getdevopspro/github-actions/compare/v8.3.11..v8.3.12) - 2026-06-04

### Bug Fixes

- _(release-changelog)_ Handle missing bootstrap previous version ([`91dda42`](https://github.com/getdevopspro/github-actions/commit/91dda42d7e305b38c254f0f056b304a0143a977c))

## [v8.3.11](https://github.com/getdevopspro/github-actions/compare/v8.3.10..v8.3.11) - 2026-05-19

### Bug Fixes

- _(release-changelog)_ Omit pr and include non conventional ([`42c9401`](https://github.com/getdevopspro/github-actions/commit/42c940116729659f26b30b4d860e60908a98db81))

## [v8.3.10](https://github.com/getdevopspro/github-actions/compare/v8.3.9..v8.3.10) - 2026-05-19

### Bug Fixes

- _(release-changelog)_ Overwrite output file ([`99f6daf`](https://github.com/getdevopspro/github-actions/commit/99f6daf55b778d313c69a5a16d76d003efaf7f80))

## [v8.3.9](https://github.com/getdevopspro/github-actions/compare/v8.3.8..v8.3.9) - 2026-05-19

### Bug Fixes

- _(release-changelog)_ Add exactly one new line at the end ([`040eb1a`](https://github.com/getdevopspro/github-actions/commit/040eb1aa0b8f8a3e11704d8e9e86dfb69b860ac1))

### Documentation

- _(actions)_ Add reusable workflow and action READMEs ([`2729780`](https://github.com/getdevopspro/github-actions/commit/27297806a3e35b92fc6a83f0c55129a0aafddbd5))

## [v8.3.8](https://github.com/getdevopspro/github-actions/compare/v8.3.7..v8.3.8) - 2026-05-19

### Documentation

- _(readme)_ Describe reusable github actions repository ([`0ef19b5`](https://github.com/getdevopspro/github-actions/commit/0ef19b5ca6898670fdaab00ea059ad403bdff006))

### Miscellaneous Tasks

- _(repo)_ Add guidance and version README refs ([`405e245`](https://github.com/getdevopspro/github-actions/commit/405e245cc36e6315ed72478c1986ce0c02e8e12d))

## [v8.3.7](https://github.com/getdevopspro/github-actions/compare/v8.3.6..v8.3.7) - 2026-05-18

### Bug Fixes

- _(changelog)_ Guard compare link when previous.version is null ([`19d4ab1`](https://github.com/getdevopspro/github-actions/commit/19d4ab14cff091630183a2419744ee18486dafd7))
- _(changelog)_ Add CI-only trailing newline for prepend ([`7e1bb7a`](https://github.com/getdevopspro/github-actions/commit/7e1bb7aecb1e09d1ec88c381d8db7a5340bb4ef6))

## [v8.3.6](https://github.com/getdevopspro/github-actions/compare/v8.3.5..v8.3.6) - 2026-05-15

### Bug Fixes

- _(changelog)_ Guard compare link when previous.version is null ([`fef7cdb`](https://github.com/getdevopspro/github-actions/commit/fef7cdba569560a76a75ba8a4050d9a1a0c1aa6d))

## [v8.3.5](https://github.com/getdevopspro/github-actions/compare/v8.3.4..v8.3.5) - 2026-05-15

### Bug Fixes

- _(changelog)_ Use underscore italic style for commit scopes ([`595d52d`](https://github.com/getdevopspro/github-actions/commit/595d52d67a16eda2c8141384900e0d93543854f3))

## [v8.3.4](https://github.com/getdevopspro/github-actions/compare/v8.3.3..v8.3.4) - 2026-05-15

### Bug Fixes

- _(release-changelog)_ Set  correctpermissions ([`70af3f0`](https://github.com/getdevopspro/github-actions/commit/70af3f01a19ea8c9a905df337ef8e36c4cc67750))

## [v8.3.3](https://github.com/getdevopspro/github-actions/compare/v8.3.2..v8.3.3) - 2026-05-14

### Documentation

- _(changelog)_ Update format ([`ad5a6df`](https://github.com/getdevopspro/github-actions/commit/ad5a6df8a8bdccaf2009c270707c5d62061431d2))

### Miscellaneous Tasks

- Update github action version ([`c38a86a`](https://github.com/getdevopspro/github-actions/commit/c38a86a2311d3c7522311c9f04980f7a808ad005))

## [v8.3.2](https://github.com/getdevopspro/github-actions/compare/v8.3.1..v8.3.2) - 2026-05-14

### Bug Fixes

- _(release-changelog)_ Update template for correct versino prefix ([`b3cbe50`](https://github.com/getdevopspro/github-actions/commit/b3cbe50e3c2a941933b33b6cfc2271b89447d124))

## [v8.3.1](https://github.com/getdevopspro/github-actions/compare/v8.3.0..v8.3.1) - 2026-05-14

### Refactor

- _(release-changelog)_ Add version prefix ([`c131dc1`](https://github.com/getdevopspro/github-actions/commit/c131dc1dd51cc10ad77a438c4d42d9a4a5ef840e))

## [v8.3.0](https://github.com/getdevopspro/github-actions/compare/v8.2.4..v8.3.0) - 2026-05-14

### Features

- _(changelog)_ Add optional emoji support in group headers ([`3d20358`](https://github.com/getdevopspro/github-actions/commit/3d2035805cf3b3a91bcc67d3df11fcfc60df9817))

## [v8.2.4](https://github.com/getdevopspro/github-actions/compare/v8.2.3..v8.2.4) - 2026-05-14

### Refactor

- _(changelog)_ Consolidate git-cliff shell steps ([`f4d4273`](https://github.com/getdevopspro/github-actions/commit/f4d42736882b2cda739e467e1fca1206fe420f28))
- Change to local action for testing ([`942ea94`](https://github.com/getdevopspro/github-actions/commit/942ea946c9c89e7feeb2b42db2ac870a346118d4))
- _(release-changelog)_ Add comments to bash script ([`99cbf8f`](https://github.com/getdevopspro/github-actions/commit/99cbf8fc8b9bc8b0cf8a9bfab7e2967323e6d690))

### Performance

- _(changelog)_ Install git-cliff from GitHub releases ([`4ca4e25`](https://github.com/getdevopspro/github-actions/commit/4ca4e250a1842b1f6d788d8f0276d38ee112220a))

## [v8.2.3](https://github.com/getdevopspro/github-actions/compare/v8.2.2..v8.2.3) - 2026-05-14

### Refactor

- _(changelog)_ Invoke git-cliff directly ([`ad7052d`](https://github.com/getdevopspro/github-actions/commit/ad7052d8e9054c2544a0012b52e97b32a534d1da))

## [v8.2.2](https://github.com/getdevopspro/github-actions/compare/v8.2.1..v8.2.2) - 2026-05-13

### Refactor

- _(release-changelog)_ Change upload artifact action ([`1d4da60`](https://github.com/getdevopspro/github-actions/commit/1d4da603015d2deee538110d0ff90a652c3adee5))
- Rename migrated upload action ([`0a61161`](https://github.com/getdevopspro/github-actions/commit/0a61161a0c110935fa363e5210bc9e71c41e096f))

## [v8.2.1](https://github.com/getdevopspro/github-actions/compare/v8.2.0..v8.2.1) - 2026-05-13

### Bug Fixes

- _(release-changelog)_ Strip folders from artifact ([`0614013`](https://github.com/getdevopspro/github-actions/commit/06140137dda695a93ce9f5b038942a0529e147f9))

## [v8.2.0](https://github.com/getdevopspro/github-actions/compare/v8.1.3..v8.2.0) - 2026-05-13

### Features

- _(workflows)_ Allow release source artifact download ([`ae21352`](https://github.com/getdevopspro/github-actions/commit/ae2135282ea6d1c3c50fe13e737d30621511c730))
- _(workflows)_ Add configurable release artifact download ([`a52ffca`](https://github.com/getdevopspro/github-actions/commit/a52ffcace5f6035355e9222a696187870aa04d71))
- _(release-changelog)_ Publish changelog summary and artifact ([`bf2e95d`](https://github.com/getdevopspro/github-actions/commit/bf2e95d8698fece92397ccd388e1cd4b7abfd654))

## [v8.1.3](https://github.com/getdevopspro/github-actions/compare/v8.1.2..v8.1.3) - 2026-05-12

### Refactor

- _(release-changelog)_ Use compare for version title ([`ed27c47`](https://github.com/getdevopspro/github-actions/commit/ed27c4738c524a07a5d53d6ed48432ffca66ce04))

## [v8.1.2](https://github.com/getdevopspro/github-actions/compare/v8.1.1..v8.1.2) - 2026-05-12

### Bug Fixes

- _(workflows)_ Use versioned refs for same-repo composite actions ([`e4bc3e9`](https://github.com/getdevopspro/github-actions/commit/e4bc3e9bf34b7c56a71b84bc9ba917e1dc92acc1))

## [v8.1.1](https://github.com/getdevopspro/github-actions/compare/v8.1.0..v8.1.1) - 2026-05-12

### Bug Fixes

- _(release)_ Set output values ([`4d5ad1e`](https://github.com/getdevopspro/github-actions/commit/4d5ad1e8d88e8eb8b9cfa5e750ec8874a6fe9b08))

## [v8.1.0](https://github.com/getdevopspro/github-actions/compare/v8.0.0-rc..v8.1.0) - 2026-05-12

### Features

- _(release-changelog)_ Ignore tags that are not stable format ([`d777838`](https://github.com/getdevopspro/github-actions/commit/d777838737cf29539c71e88b9dc61d64a143a646))

### Refactor

- _(workflows)_ Rename release.yml to release.self.yml, promote.yml to release.yml ([`74a24ef`](https://github.com/getdevopspro/github-actions/commit/74a24ef7b768fc39b58ee0f4d7571498306d2450))
- _(release)_ Extract release update action ([`2b0c194`](https://github.com/getdevopspro/github-actions/commit/2b0c1940eda3839f2df52e880c9b82aabc3eef47))
- _(release)_ Group release actions under release directory ([`3bbc810`](https://github.com/getdevopspro/github-actions/commit/3bbc810ac262be2e23d546133194c2b64bb249fe))
- _(release-changelog)_ Remove ignore_tags ([`9369e99`](https://github.com/getdevopspro/github-actions/commit/9369e99800b27c64cd884b8f304364e679ff4d70))

## [v8.0.0-rc](https://github.com/getdevopspro/github-actions/compare/v7.3.0..v8.0.0-rc) - 2026-05-12

### Refactor

- _(workflows)_ Rename release.yml to release.self.yml, promote.yml to release.yml ([`bfb1169`](https://github.com/getdevopspro/github-actions/commit/bfb11694880638b20198e1caeeefd011038fc57d))

## [v7.3.0](https://github.com/getdevopspro/github-actions/compare/v7.2.3..v7.3.0) - 2026-05-12

### Features

- _(release-changelog)_ Add commit/issue links and skip chore bumps ([`be760f5`](https://github.com/getdevopspro/github-actions/commit/be760f5a495f0f97313daeb78f1fe674b2156448))
- _(release-changelog)_ Link version heading to GitHub release tag and skip CI-flagged commits ([`f01332a`](https://github.com/getdevopspro/github-actions/commit/f01332a26409ca07e0b968f1a48cf67a14839631))
- _(release-changelog)_ Skip commits with [skip changelog] in message ([`6749dca`](https://github.com/getdevopspro/github-actions/commit/6749dcaa5a5e4e7c5ee88a07a018416fd6524049))

### Bug Fixes

- _(promote)_ Default changelog-config to empty to use bundled cliff.toml ([`bfb2f0c`](https://github.com/getdevopspro/github-actions/commit/bfb2f0c8cc87adb62c32bd84efcb8df4de917f56))

## [v7.2.3](https://github.com/getdevopspro/github-actions/compare/v7.2.2..v7.2.3) - 2026-05-12

### Refactor

- _(release-changelog)_ Extract release changelog into composite action ([`cab0a24`](https://github.com/getdevopspro/github-actions/commit/cab0a246755cd8d7d2a05aef45c4052b502b290c))
- _(workflows)_ Replace remote action refs with relative paths ([`7bf9290`](https://github.com/getdevopspro/github-actions/commit/7bf929038212b0ff032a37c6c2f074fac1a03fb6))

## [v7.2.2](https://github.com/getdevopspro/github-actions/compare/v7.2.1..v7.2.2) - 2026-05-12

### Bug Fixes

- _(promote)_ Simplify release file fallback using /dev/null ([`5ed6673`](https://github.com/getdevopspro/github-actions/commit/5ed66736db0093beab2a92ff523698bfcf9f5611))

## [v7.2.1](https://github.com/getdevopspro/github-actions/compare/v7.2.0..v7.2.1) - 2026-05-12

### Bug Fixes

- _(promote)_ Rename release-publish-enable and fix required file input ([`5e4ee43`](https://github.com/getdevopspro/github-actions/commit/5e4ee43ac09dbff17057ce5ee16d2044a5c236ac))

## [v7.2.0](https://github.com/getdevopspro/github-actions/compare/v7.1.0..v7.2.0) - 2026-05-12

### Features

- _(promote)_ Replace release-publish with svenstaro/upload-release-action ([`410694e`](https://github.com/getdevopspro/github-actions/commit/410694ed31a7f3fb4eab6a78628ba7510cc22c5a))

## [v7.1.0](https://github.com/getdevopspro/github-actions/compare/v7.0.6-prerelease..v7.1.0) - 2026-05-12

### Features

- _(promote)_ Replace requarks/changelog-action with orhun/git-cliff-action ([`b24fbc6`](https://github.com/getdevopspro/github-actions/commit/b24fbc66530c98231d3a7b65978bdc473c34c0cf))
- _(promote)_ Add changelog-prepend input for git-cliff prepend mode ([`27ccd5e`](https://github.com/getdevopspro/github-actions/commit/27ccd5e2b6b5c9694dbba5927d28dcad34b4e7d9))

### Bug Fixes

- Add CHANGELOG.md ([`af1a36b`](https://github.com/getdevopspro/github-actions/commit/af1a36b7c846cca2f25cf0dc65c55ed05bc42051))

### Refactor

- _(release-changelog)_ Replace jx-changelog with requarks/changelog-action ([`6c33f25`](https://github.com/getdevopspro/github-actions/commit/6c33f258d89ece36e6c8aa869514dca768de72e1))

## [v7.0.6-prerelease](https://github.com/getdevopspro/github-actions/compare/v7.0.5..v7.0.6-prerelease) - 2026-05-12

### Features

- _(actions)_ Add release-changelog action using jx-changelog ([`dd47479`](https://github.com/getdevopspro/github-actions/commit/dd47479e8a7a89dbf15a312004b79bfcfddd3d10))
- _(actions)_ Add image/tag inputs, structured prepend, and changelog file tracking ([`5c7975b`](https://github.com/getdevopspro/github-actions/commit/5c7975b9c372ce0c5edfddf73b4a75dd6747b6c8))
- _(actions)_ Add draft input to release-changelog action ([`5ac5fff`](https://github.com/getdevopspro/github-actions/commit/5ac5fff8661486b1c85317651214dca6e421f26d))
- _(workflows)_ Opt in to changelog on release, disable by default in promote ([`26c0dd6`](https://github.com/getdevopspro/github-actions/commit/26c0dd6688a67cd8df476e9f38d6e26b795295c0))
- _(actions)_ Add release-publish action, decouple from changelog generation ([`7f733d9`](https://github.com/getdevopspro/github-actions/commit/7f733d94a56dc2c63cd753cf5c4c856a584b773a))
- _(release)_ Publish release ([`b7baac4`](https://github.com/getdevopspro/github-actions/commit/b7baac42677e7a2b4eadb060c6209a8e41c991b0))
- _(release-version)_ Add version-tag-prefix input ([`ca1402b`](https://github.com/getdevopspro/github-actions/commit/ca1402b0211f27551f2b185e3ffb3d8d28ce912b))
- _(release-version)_ Auto-resolve previous-version from release branch ([`3073e65`](https://github.com/getdevopspro/github-actions/commit/3073e653d933ef7f13507670ce7582a0cc13cfad))
- _(release-version)_ Add previous version output ([`b0944d3`](https://github.com/getdevopspro/github-actions/commit/b0944d3ae037344ee8efa4f6ebc78ba30459a704))

### Bug Fixes

- _(actions)_ Default draft to true, optimize capture step ([`252149e`](https://github.com/getdevopspro/github-actions/commit/252149efa9bee3b2b96e04d6945ae8bae7a71fcb))
- Add prerelease versions ([`3ce0696`](https://github.com/getdevopspro/github-actions/commit/3ce0696ea9a7b2810cb9b12677c36494f4d818e5))
- Set jx changelog correct args ([`493118b`](https://github.com/getdevopspro/github-actions/commit/493118b4397926b071dd403cdcf48d3c0364bb9c))

## [v7.0.5](https://github.com/getdevopspro/github-actions/compare/v7.0.4..v7.0.5) - 2026-05-05

### Miscellaneous Tasks

- Update action versions ([`df3b03a`](https://github.com/getdevopspro/github-actions/commit/df3b03afadce1c1a401b22d0b867f50ee09029db))

## [v7.0.4](https://github.com/getdevopspro/github-actions/compare/v7.0.3..v7.0.4) - 2026-05-05

### Miscellaneous Tasks

- Update action versions ([`4c47609`](https://github.com/getdevopspro/github-actions/commit/4c47609b1ccf8916b9460efe1cc03129729d926e))

## [v7.0.3](https://github.com/getdevopspro/github-actions/compare/v7.0.2..v7.0.3) - 2026-05-05

### Bug Fixes

- _(build)_ Add prepare runner override ([`eb897e1`](https://github.com/getdevopspro/github-actions/commit/eb897e16e075226a4d4ffd691b2b7fdd58677558))

## [v7.0.2](https://github.com/getdevopspro/github-actions/compare/v7.0.1..v7.0.2) - 2026-05-05

### Revert

- "fix(release-version): install qemu if not amd64" ([`a091c12`](https://github.com/getdevopspro/github-actions/commit/a091c12e804db4eca9940f08147b81d278433b01))
- "fix(build): default reusable workflow runner to arm" ([`f683b88`](https://github.com/getdevopspro/github-actions/commit/f683b883e92148807e5783a571d64dd8cf99a111))

## [v7.0.1](https://github.com/getdevopspro/github-actions/compare/v7.0.0..v7.0.1) - 2026-05-05

### Bug Fixes

- _(release-version)_ Install qemu if not amd64 ([`be667a1`](https://github.com/getdevopspro/github-actions/commit/be667a1bd92dae91a99c2ddc0162a49f10a90d8b))

### Miscellaneous Tasks

- Update qemu action version ([`c228dfb`](https://github.com/getdevopspro/github-actions/commit/c228dfbd71a99ea9ca70b355964fa7b25992a374))

## [v7.0.0](https://github.com/getdevopspro/github-actions/compare/v7.0.0-prerelease..v7.0.0) - 2026-05-05

### Bug Fixes

- _(release)_ Push tag-triggered release commits to default branch ([`947b3ba`](https://github.com/getdevopspro/github-actions/commit/947b3ba02a9e6198e6746dea6fd8f82fd8cc1b15))

## [v7.0.0-prerelease](https://github.com/getdevopspro/github-actions/compare/v6.7.5..v7.0.0-prerelease) - 2026-05-05

### Bug Fixes

- _(build)_ Make image build runners architecture-specific ([`86cb536`](https://github.com/getdevopspro/github-actions/commit/86cb5367ca0f606783ae785914f369746dc38291))
- _(build)_ Default reusable workflow runner to arm ([`332dd65`](https://github.com/getdevopspro/github-actions/commit/332dd65c28e310c90bbbf175bfb1fc49df0ab5f3))

## [v6.7.5](https://github.com/getdevopspro/github-actions/compare/v6.7.4..v6.7.5) - 2026-04-27

### Miscellaneous Tasks

- Update setup-just action ([`cd07f2d`](https://github.com/getdevopspro/github-actions/commit/cd07f2dc47da9a7d6c03acee82d60419b1de3ea5))

## [v6.7.4](https://github.com/getdevopspro/github-actions/compare/v6.7.3..v6.7.4) - 2026-04-14

### Bug Fixes

- _(command-action)_ Upload artifacts on failure but skip cancelled runs ([`45e37f5`](https://github.com/getdevopspro/github-actions/commit/45e37f59e69c3eb7146272e47c5c5aa566119cd5))

## [v6.7.3](https://github.com/getdevopspro/github-actions/compare/v6.7.2..v6.7.3) - 2026-04-04

### Refactor

- _(build)_ Align runner default input names ([`41f2633`](https://github.com/getdevopspro/github-actions/commit/41f2633e729597e3292d783e1017cec65b064017))

## [v6.7.2](https://github.com/getdevopspro/github-actions/compare/v6.7.1..v6.7.2) - 2026-04-04

### Refactor

- _(build)_ Add explicit runner fallback overrides for build, pre, and post steps ([`bb2b839`](https://github.com/getdevopspro/github-actions/commit/bb2b8390574edb4c82ce4f1b5de6a015485c75f7))

## [v6.7.1](https://github.com/getdevopspro/github-actions/compare/v6.7.0..v6.7.1) - 2026-03-30

### Bug Fixes

- _(pr-create)_ Set default value ([`cb679f5`](https://github.com/getdevopspro/github-actions/commit/cb679f5f8574d67e1abeafe5093e224cb77fbd27))

## [v6.7.0](https://github.com/getdevopspro/github-actions/compare/v6.6.2..v6.7.0) - 2026-03-26

### Features

- Update github script action version ([`106db0f`](https://github.com/getdevopspro/github-actions/commit/106db0f88d4dfe8987229ed26822bdf4779d6ad1))

## [v6.6.2](https://github.com/getdevopspro/github-actions/compare/v6.6.0..v6.6.2) - 2026-03-26

### Features

- _(test/label)_ Add post-comment input to control PR commenting ([`91c013f`](https://github.com/getdevopspro/github-actions/commit/91c013ffd65e1b2ba169dda6bcce12d63b642f10))

### Refactor

- _(test)_ Add option to disable comment on label check ([`b7fae1f`](https://github.com/getdevopspro/github-actions/commit/b7fae1f63feec1cbd2e9bba8237b586ebaf30333))

## [v6.6.0](https://github.com/getdevopspro/github-actions/compare/v6.5.1..v6.6.0) - 2026-02-23

### Features

- _(promote)_ Set version output ([`3efc1a8`](https://github.com/getdevopspro/github-actions/commit/3efc1a847f18a2675bfc827b73b883773ccef313))

## [v6.5.1](https://github.com/getdevopspro/github-actions/compare/v6.5.0..v6.5.1) - 2026-02-23

### Bug Fixes

- _(build)_ Set version output ([`b576e01`](https://github.com/getdevopspro/github-actions/commit/b576e0187134d8f5281a99dbfbb086145e9ed477))

## [v6.5.0](https://github.com/getdevopspro/github-actions/compare/v6.4.0..v6.5.0) - 2026-02-23

### Features

- Add all-green workflow ([`0c461c9`](https://github.com/getdevopspro/github-actions/commit/0c461c92695e911149a3220cbf59156eabf54f87))

### Refactor

- _(test)_ Add detail in comment ([`82388d2`](https://github.com/getdevopspro/github-actions/commit/82388d22818107667e69fe380139b43683b22faf))

## [v6.4.0](https://github.com/getdevopspro/github-actions/compare/v6.3.2..v6.4.0) - 2026-02-22

### Features

- _(pr-create)_ Use ubuntu 24.04 arm64 runner by default ([`9a3ab3c`](https://github.com/getdevopspro/github-actions/commit/9a3ab3ca2af07d50fac44ef190b4221e02ff2ffa))

## [v6.3.2](https://github.com/getdevopspro/github-actions/compare/v6.3.1..v6.3.2) - 2026-02-20

### Refactor

- _(test)_ Move action ([`fc7bfb7`](https://github.com/getdevopspro/github-actions/commit/fc7bfb75abd1b482881ee114dcc2c6227149210c))

## [v6.3.1](https://github.com/getdevopspro/github-actions/compare/v6.3.0..v6.3.1) - 2026-02-20

### Refactor

- _(test)_ Restructure actions ([`69311e0`](https://github.com/getdevopspro/github-actions/commit/69311e08927d3300e28f3bfe4ce524a23c2d82b6))

## [v6.3.0](https://github.com/getdevopspro/github-actions/compare/v6.2.6..v6.3.0) - 2026-02-20

### Features

- _(pr-job-rerun)_ Add output ([`f357a5a`](https://github.com/getdevopspro/github-actions/commit/f357a5a4bad1c29c02671bef89b90a97cfb7c0e5))

## [v6.2.6](https://github.com/getdevopspro/github-actions/compare/v6.2.5..v6.2.6) - 2026-02-20

### Refactor

- _(pr-job-rerun)_ Run failed, all or a job ([`675fd6e`](https://github.com/getdevopspro/github-actions/commit/675fd6ebba7c67290910c6f567c540467f1418bc))

## [v6.2.5](https://github.com/getdevopspro/github-actions/compare/v6.2.4..v6.2.5) - 2026-02-20

### Bug Fixes

- _(pr-reruns)_ Use right endpoint ([`f98dc40`](https://github.com/getdevopspro/github-actions/commit/f98dc4007990d586021659410f9dda19370f045b))

## [v6.2.4](https://github.com/getdevopspro/github-actions/compare/v6.2.3..v6.2.4) - 2026-02-19

### Bug Fixes

- _(pr)_ Avoid endless waiting ([`255bff9`](https://github.com/getdevopspro/github-actions/commit/255bff97e9770632496e01aa5a7b6ec5693909a3))

## [v6.2.3](https://github.com/getdevopspro/github-actions/compare/v6.2.2..v6.2.3) - 2026-02-19

### Refactor

- Simplify version bumping in files ([`11bdbd5`](https://github.com/getdevopspro/github-actions/commit/11bdbd5f7b012f6a9c583e20dffcee9439462c1d))

## [v6.2.2](https://github.com/getdevopspro/github-actions/compare/v6.2.1..v6.2.2) - 2026-02-19

### Refactor

- _(pr)_ Rename input ([`d954cc8`](https://github.com/getdevopspro/github-actions/commit/d954cc88c59c9351d61035630805b638bcbc166c))

## [v6.2.1](https://github.com/getdevopspro/github-actions/compare/v6.2.0..v6.2.1) - 2026-02-19

### Bug Fixes

- _(test)_ Set default value ([`092325f`](https://github.com/getdevopspro/github-actions/commit/092325f8ef5a9edbaba0b707419e3944e359894b))

## [v6.2.0](https://github.com/getdevopspro/github-actions/compare/v6.1.1..v6.2.0) - 2026-02-19

### Features

- Add test actions ([`427b3f2`](https://github.com/getdevopspro/github-actions/commit/427b3f23abdff48bcdb99d9ab4046dbae2544547))

### Refactor

- _(release)_ Rename secret ([`be52207`](https://github.com/getdevopspro/github-actions/commit/be52207d044b2376145a1773d193bdb47fc4708e))

## [v6.1.1](https://github.com/getdevopspro/github-actions/compare/v6.1.0..v6.1.1) - 2026-02-19

### Bug Fixes

- _(release-git-push)_ Set version prefix ([`1281fa9`](https://github.com/getdevopspro/github-actions/commit/1281fa9cd4211be5d87f73daa60ff2f30737989f))

## [v6.1.0](https://github.com/getdevopspro/github-actions/compare/v6.0.4..v6.1.0) - 2026-02-19

### Features

- Add all-green action ([`bee4677`](https://github.com/getdevopspro/github-actions/commit/bee4677e313fdd00db394726a5c36db6e67faaae))
- Add checks rerun  action ([`2c13dce`](https://github.com/getdevopspro/github-actions/commit/2c13dce5b8267e8e0a581694e406c3be48ad4184))

## [v6.0.4](https://github.com/getdevopspro/github-actions/compare/v6.0.3..v6.0.4) - 2026-02-16

### Refactor

- _(git-push)_ Make push and tag atomic ([`6180818`](https://github.com/getdevopspro/github-actions/commit/6180818048c7e6e6f799a1081b4bf21ba3ff97aa))

## [v6.0.3](https://github.com/getdevopspro/github-actions/compare/v6.0.2..v6.0.3) - 2026-02-15

### Bug Fixes

- _(promote)_ Set package permissions ([`ee15b79`](https://github.com/getdevopspro/github-actions/commit/ee15b790951dd9ffbb1a9312ce13d2d9f1f3d3ba))
- _(relase)_ Set package permissions ([`8757bc5`](https://github.com/getdevopspro/github-actions/commit/8757bc58f4241c9af9497f88dc724e6b71ac9d12))

## [v6.0.2](https://github.com/getdevopspro/github-actions/compare/v6.0.1..v6.0.2) - 2026-02-15

### Bug Fixes

- _(promote)_ Add missing input ([`5470a92`](https://github.com/getdevopspro/github-actions/commit/5470a92dd2197ec5ad62bea6a783152fe2ff36a3))

## [v6.0.1](https://github.com/getdevopspro/github-actions/compare/v6.0.0..v6.0.1) - 2026-02-15

### Bug Fixes

- _(promote)_ Add missing inputs ([`8687359`](https://github.com/getdevopspro/github-actions/commit/86873593fadce8476a458bf811ba82b1b6b8e7a9))

## [v6.0.0](https://github.com/getdevopspro/github-actions/compare/v5.0.0..v6.0.0) - 2026-02-15

### Features

- _(promote)_ Add promote image step ([`16e4b54`](https://github.com/getdevopspro/github-actions/commit/16e4b54c1893d7fea970452e6b8bcaa07f270a16))

### Bug Fixes

- _(promote)_ Add note for package permissions ([`2be9b1d`](https://github.com/getdevopspro/github-actions/commit/2be9b1d29b16753938bd64c3194747402dc4b68a))

### Refactor

- [**breaking**] Remove release workflow ([`05ca853`](https://github.com/getdevopspro/github-actions/commit/05ca8538f4774746d1de963ee030cc58add4a572))

## [v5.0.0](https://github.com/getdevopspro/github-actions/compare/v4.0.8..v5.0.0) - 2026-02-15

### Features

- _(bake)_ Add commit-sha output ([`a3686f8`](https://github.com/getdevopspro/github-actions/commit/a3686f86e27a97f03af0542fcbf16f745dc3787f))

### Bug Fixes

- _(bake)_ Set image-digests output ([`4b6f620`](https://github.com/getdevopspro/github-actions/commit/4b6f620e523b5afb9169145052e3972d2f05d386))
- _(make)_ Rename file ([`1940f41`](https://github.com/getdevopspro/github-actions/commit/1940f41321d26b5999152977a1f41d3bea26c5d1))

### Refactor

- _(bake)_ [**breaking**] Rename pull request as build workflow ([`9e23e4f`](https://github.com/getdevopspro/github-actions/commit/9e23e4f0a6f5e7fa71c35d2c2b946b176b2b9a63))

## [v4.0.8](https://github.com/getdevopspro/github-actions/compare/v4.0.7..v4.0.8) - 2026-02-15

### Features

- _(bake)_ Add additional tag input ([`dac339c`](https://github.com/getdevopspro/github-actions/commit/dac339c500f25afd80a732484b7929bb3332e473))

## [v4.0.7](https://github.com/getdevopspro/github-actions/compare/v4.0.6..v4.0.7) - 2026-02-15

### Features

- _(bake)_ Add promote action ([`81fa635`](https://github.com/getdevopspro/github-actions/commit/81fa63505d3118f16d7390cc113ddf4a0a1d4f1c))

## [v4.0.6](https://github.com/getdevopspro/github-actions/compare/v4.0.5..v4.0.6) - 2026-02-15

### Bug Fixes

- _(bake)_ Add output to pull request ([`26ed137`](https://github.com/getdevopspro/github-actions/commit/26ed137e22d40b974e2eb0cb2c1d51b8c38e2ed8))

## [v4.0.5](https://github.com/getdevopspro/github-actions/compare/v4.0.4..v4.0.5) - 2026-02-15

### Bug Fixes

- _(bake)_ Set correct json format ([`bb74bad`](https://github.com/getdevopspro/github-actions/commit/bb74bad811754b7ab82e982b2c8ed2b7a9c0c293))

## [v4.0.4](https://github.com/getdevopspro/github-actions/compare/v4.0.3..v4.0.4) - 2026-02-15

### Bug Fixes

- _(bake)_ Set correct json format ([`1789825`](https://github.com/getdevopspro/github-actions/commit/1789825a2d5017cf681b65c23fcbe889bf951ed1))

## [v4.0.3](https://github.com/getdevopspro/github-actions/compare/v4.0.2..v4.0.3) - 2026-02-15

### Bug Fixes

- _(bake)_ Set correct output ([`52eb611`](https://github.com/getdevopspro/github-actions/commit/52eb61161dee00c47102ddcea34d5dcfe7443f19))

## [v4.0.2](https://github.com/getdevopspro/github-actions/compare/v4.0.1..v4.0.2) - 2026-02-15

### Refactor

- _(bake)_ Optimize step ([`e5ef965`](https://github.com/getdevopspro/github-actions/commit/e5ef965e1110feba1cffc7198ec133767da3f68a))

## [v4.0.1](https://github.com/getdevopspro/github-actions/compare/v4.0.0..v4.0.1) - 2026-02-15

### Refactor

- Do not store json file ([`020f01e`](https://github.com/getdevopspro/github-actions/commit/020f01ea7940269b23fc62af248f8afe71bfa708))

## [v4.0.0](https://github.com/getdevopspro/github-actions/compare/v3.0.0..v4.0.0) - 2026-02-15

### Bug Fixes

- [**breaking**] Rename version input names ([`58560ff`](https://github.com/getdevopspro/github-actions/commit/58560ff899f6f1f44798bd0cc8028f776227ceff))

## [v3.0.0](https://github.com/getdevopspro/github-actions/compare/v2.0.0..v3.0.0) - 2026-02-15

### Features

- _(action)_ Add metadata output ([`6d6f260`](https://github.com/getdevopspro/github-actions/commit/6d6f260cd9b247c92c2a8838691e8a4ee0be19a4))

### Bug Fixes

- Pass input for version output format ([`ea7c1f9`](https://github.com/getdevopspro/github-actions/commit/ea7c1f9db27172f4f23601ad8fb0c8bf11b24958))
- Correct typo ([`9ad7edf`](https://github.com/getdevopspro/github-actions/commit/9ad7edf329e15a456aa2429ae62ef92440e66f43))

### Refactor

- [**breaking**] Rename version input names ([`db02661`](https://github.com/getdevopspro/github-actions/commit/db02661f0c8cabbfd67355a417d3e3023bb6455a))
- Use python for creating manifest list ([`7940ad8`](https://github.com/getdevopspro/github-actions/commit/7940ad84f7396c43aba05bc4c4deb7f79a066759))

## [v2.0.0](https://github.com/getdevopspro/github-actions/compare/v1.1.0..v2.0.0) - 2026-02-14

### Refactor

- [**breaking**] Set docker login in pre and post steps as default ([`9b913cb`](https://github.com/getdevopspro/github-actions/commit/9b913cbfdb3bf841751a0638f308c58cd1b65250))

## [v1.1.0](https://github.com/getdevopspro/github-actions/compare/v1.0.1..v1.1.0) - 2026-02-14

### Features

- Make docker login and qemu install optional in pre and post steps ([`b7ef0f8`](https://github.com/getdevopspro/github-actions/commit/b7ef0f851debcd6c9515b8555fd94ec93114ea95))

## [v1.0.1](https://github.com/getdevopspro/github-actions/compare/v1.0.0..v1.0.1) - 2026-02-14

### Bug Fixes

- Set not required ([`a6d6857`](https://github.com/getdevopspro/github-actions/commit/a6d6857ad57a1f8f49a58be4bf464e21fe608a5b))

## [v1.0.0](https://github.com/getdevopspro/github-actions/compare/v0.4.18..v1.0.0) - 2026-02-14

### Features

- [**breaking**] Add modules, fetch and tags arguments to checkout in workflows ([`4346a94`](https://github.com/getdevopspro/github-actions/commit/4346a9452ff70524ee67a925e11011867b9214fd))

## [v0.4.18](https://github.com/getdevopspro/github-actions/compare/v0.4.17..v0.4.18) - 2026-02-13

### Bug Fixes

- Allow internal pipeline to modify workflow files when bumping versions ([`5404e47`](https://github.com/getdevopspro/github-actions/commit/5404e47aea1787432c2b6acf29fc27a1ded53da5))

### Miscellaneous Tasks

- Add internal release pipeline ([`693d79a`](https://github.com/getdevopspro/github-actions/commit/693d79a859324a800bdd2cd5eb6290ec6959b948))
- Add checkout token ([`ed49cde`](https://github.com/getdevopspro/github-actions/commit/ed49cde06983b3076acf11371444ab6679930934))

### Revert

- "fix: allow internal pipeline to modify workflow files when bumping versions" ([`5cb00fb`](https://github.com/getdevopspro/github-actions/commit/5cb00fb6a1b5d0c600c67515608e10d6bca14c03))

## [v0.4.17](https://github.com/getdevopspro/github-actions/compare/v0.4.16..v0.4.17) - 2026-02-11

### Features

- Add git-push option to promote workflow ([`64949f9`](https://github.com/getdevopspro/github-actions/commit/64949f9220ac55b3599df7b6e3688842aaf6ad5d))

## [v0.4.16](https://github.com/getdevopspro/github-actions/compare/v0.4.15..v0.4.16) - 2026-01-29

### Bug Fixes

- Set name of pre and post steps ([`83c7fca`](https://github.com/getdevopspro/github-actions/commit/83c7fca59851591dae1ddd0d01fdafb218984251))

### Revert

- "fix: set name of pre and post steps" ([`af2067e`](https://github.com/getdevopspro/github-actions/commit/af2067eaf0b311a05111e765afbb7b022600c9ea))

## [v0.4.15](https://github.com/getdevopspro/github-actions/compare/v0.4.14..v0.4.15) - 2026-01-29

### Bug Fixes

- Set name of pre and post steps ([`c2063fe`](https://github.com/getdevopspro/github-actions/commit/c2063fe48097685ff16b1abfd9eae4ec23b5f7b0))

## [v0.4.14](https://github.com/getdevopspro/github-actions/compare/v0.4.13..v0.4.14) - 2026-01-29

### Bug Fixes

- Set name of pre and post steps ([`1e949e9`](https://github.com/getdevopspro/github-actions/commit/1e949e9ebe6dd013ab9f0b6d530c0a8b80f4223e))

## [v0.4.13](https://github.com/getdevopspro/github-actions/compare/v0.4.12..v0.4.13) - 2026-01-29

### Bug Fixes

- Set name of pre and post steps ([`bf60fde`](https://github.com/getdevopspro/github-actions/commit/bf60fdebb384efc55b8e39c3c978498d917d4e62))

## [v0.4.12](https://github.com/getdevopspro/github-actions/compare/v0.4.11..v0.4.12) - 2026-01-29

### Bug Fixes

- Update conditional ([`29bbed8`](https://github.com/getdevopspro/github-actions/commit/29bbed8486cebf8f133dfc815088894c49dc7335))

## [v0.4.11](https://github.com/getdevopspro/github-actions/compare/v0.4.10..v0.4.11) - 2026-01-29

### Bug Fixes

- Set conditional ([`e8f8125`](https://github.com/getdevopspro/github-actions/commit/e8f8125bc0549437e503ab35d8c325b7f4cbbd9f))

## [v0.4.10](https://github.com/getdevopspro/github-actions/compare/v0.4.9..v0.4.10) - 2026-01-29

### Bug Fixes

- Set dynamic job name ([`4eca615`](https://github.com/getdevopspro/github-actions/commit/4eca615d8b33a83ee0e218274caacb94e10a795d))

### Refactor

- Remove redundant functions ([`adcc990`](https://github.com/getdevopspro/github-actions/commit/adcc9902f6d3ea3b87af484def9adcb632f863d1))

## [v0.4.9](https://github.com/getdevopspro/github-actions/compare/v0.4.8..v0.4.9) - 2026-01-29

### Bug Fixes

- Set default step name ([`b0ded35`](https://github.com/getdevopspro/github-actions/commit/b0ded356c300e6f5012565f9c9b41774cd575876))

## [v0.4.8](https://github.com/getdevopspro/github-actions/compare/v0.4.7..v0.4.8) - 2026-01-29

### Features

- Get commit sha to release ([`6044bd2`](https://github.com/getdevopspro/github-actions/commit/6044bd28663249afcfca50de94edc05964fd6487))

## [v0.4.7](https://github.com/getdevopspro/github-actions/compare/v0.4.6..v0.4.7) - 2026-01-29

### Features

- Get commit sha ([`a2ed254`](https://github.com/getdevopspro/github-actions/commit/a2ed254fde732b9475e067db1bf5004e9889794c))

## [v0.4.6](https://github.com/getdevopspro/github-actions/compare/v0.4.5..v0.4.6) - 2026-01-29

### Features

- Ensure lowercase registry-image ([`4ccb919`](https://github.com/getdevopspro/github-actions/commit/4ccb919ecfc29cd44fc9e1c9210648b7998885b3))

## [v0.4.5](https://github.com/getdevopspro/github-actions/compare/v0.4.4..v0.4.5) - 2026-01-29

### Bug Fixes

- Output matrix json ([`9228f1d`](https://github.com/getdevopspro/github-actions/commit/9228f1d0da2ebbe5acf3a975bf271f67606727fb))

## [v0.4.4](https://github.com/getdevopspro/github-actions/compare/v0.4.3..v0.4.4) - 2026-01-29

### Bug Fixes

- Handle especial chars better ([`cdb1192`](https://github.com/getdevopspro/github-actions/commit/cdb1192278c946c36142d723be66aceb6f2476ff))

## [v0.4.3](https://github.com/getdevopspro/github-actions/compare/v0.4.2..v0.4.3) - 2026-01-29

### Refactor

- Use python for matrix generation ([`1d10088`](https://github.com/getdevopspro/github-actions/commit/1d100881dd20d26369035b006622f83fc0f9f858))

## [v0.4.2](https://github.com/getdevopspro/github-actions/compare/v0.4.1..v0.4.2) - 2026-01-29

### Bug Fixes

- Set input as not required ([`cf1f4ff`](https://github.com/getdevopspro/github-actions/commit/cf1f4ff46c41dec901a8285a3d006ea2f123a9a5))

## [v0.4.1](https://github.com/getdevopspro/github-actions/compare/v0.4.0..v0.4.1) - 2026-01-29

### Refactor

- Set job name from matrix ([`ca8a988`](https://github.com/getdevopspro/github-actions/commit/ca8a9888deff3f9762ed19589c5c1295e6759728))

## [v0.4.0](https://github.com/getdevopspro/github-actions/compare/v0.3.31..v0.4.0) - 2026-01-29

### Refactor

- Add pre and post tests ([`f119909`](https://github.com/getdevopspro/github-actions/commit/f119909d34f02242e85ff9967895c659184c3f96))

## [v0.3.31](https://github.com/getdevopspro/github-actions/compare/v0.3.30..v0.3.31) - 2026-01-29

### Refactor

- Set registry defaults ([`00c6d74`](https://github.com/getdevopspro/github-actions/commit/00c6d74b96ef2cbd126448b984899bea8b6d0745))

## [v0.3.30](https://github.com/getdevopspro/github-actions/compare/v0.3.29..v0.3.30) - 2026-01-29

### Refactor

- Set default value ([`3e2358a`](https://github.com/getdevopspro/github-actions/commit/3e2358a89e41513e61f3a297c72af0eba2d294b5))

## [v0.3.29](https://github.com/getdevopspro/github-actions/compare/v0.3.28..v0.3.29) - 2026-01-29

### Bug Fixes

- Set default value for secret ([`90ab68e`](https://github.com/getdevopspro/github-actions/commit/90ab68e16e2b2e300ee7551be6bd196a53f0722a))

## [v0.3.28](https://github.com/getdevopspro/github-actions/compare/v0.3.27..v0.3.28) - 2026-01-29

### Bug Fixes

- Set default value for secret ([`f85dcf7`](https://github.com/getdevopspro/github-actions/commit/f85dcf7ce5c68933f0c9ad34c512c363bd5ba496))

## [v0.3.27](https://github.com/getdevopspro/github-actions/compare/v0.3.26..v0.3.27) - 2026-01-29

### Bug Fixes

- Set default if secret not set ([`6bd41c3`](https://github.com/getdevopspro/github-actions/commit/6bd41c3b9b95d00f18af772f519b5a317c04d14d))

## [v0.3.26](https://github.com/getdevopspro/github-actions/compare/v0.3.25..v0.3.26) - 2026-01-29

### Bug Fixes

- Set secret as not required ([`d455041`](https://github.com/getdevopspro/github-actions/commit/d45504167f9d044a4966de73c4fb0cd90c05f785))

## [v0.3.25](https://github.com/getdevopspro/github-actions/compare/v0.3.24..v0.3.25) - 2026-01-28

### Features

- Add checkout token option ([`5778320`](https://github.com/getdevopspro/github-actions/commit/57783209c39aff6182102b61ddb481ecc48593bc))

## [v0.3.23](https://github.com/getdevopspro/github-actions/compare/v0.3.22..v0.3.23) - 2026-01-15

### Bug Fixes

- Avoid error due to unescape char ([`307ea33`](https://github.com/getdevopspro/github-actions/commit/307ea335fdb86c8c9d85761add3c918b3dcbabe6))

## [v0.3.22](https://github.com/getdevopspro/github-actions/compare/v0.3.21..v0.3.22) - 2025-10-22

### Features

- _(bake)_ Relocate space cleanup action ([`7bc0aca`](https://github.com/getdevopspro/github-actions/commit/7bc0acaed216c9e37e2cce15f7614a609e01e995))

## [v0.3.21](https://github.com/getdevopspro/github-actions/compare/v0.3.20..v0.3.21) - 2025-08-26

### Refactor

- _(buildx-bake)_ Rename step ([`e5b27bb`](https://github.com/getdevopspro/github-actions/commit/e5b27bbec9d74ef90980fb4abb585c626cd992cf))

## [v0.3.20](https://github.com/getdevopspro/github-actions/compare/v0.3.19..v0.3.20) - 2025-08-26

### Features

- _(buildx-bake)_ Add cache mounts ([`cc22496`](https://github.com/getdevopspro/github-actions/commit/cc2249692746f5a5f5cfe91f14815988934d4959))

### Refactor

- Remove type from action ([`726da7a`](https://github.com/getdevopspro/github-actions/commit/726da7a50239a65eca86b070a9318829033ac720))

## [v0.3.19](https://github.com/getdevopspro/github-actions/compare/v0.3.18..v0.3.19) - 2025-08-12

### Bug Fixes

- Add inputs prefix ([`69a0dfd`](https://github.com/getdevopspro/github-actions/commit/69a0dfdb437cf971f18d21def3f57ce1485e91eb))

## [v0.3.18](https://github.com/getdevopspro/github-actions/compare/v0.3.17..v0.3.18) - 2025-08-12

### Bug Fixes

- Use single quotes ([`df55caf`](https://github.com/getdevopspro/github-actions/commit/df55cafc54e0cad444c443e2be72ab248823be0c))

## [v0.3.17](https://github.com/getdevopspro/github-actions/compare/v0.3.16..v0.3.17) - 2025-08-06

### Features

- _(pr-create)_ Add draft input ([`09851b1`](https://github.com/getdevopspro/github-actions/commit/09851b18652167749b40ef94a5f9fb7ad345c13c))

## [v0.3.16](https://github.com/getdevopspro/github-actions/compare/v0.3.15..v0.3.16) - 2025-08-06

### Refactor

- Add names ([`047f195`](https://github.com/getdevopspro/github-actions/commit/047f1958ec220f63a7e0f600d943f93901fef9db))

## [v0.3.15](https://github.com/getdevopspro/github-actions/compare/v0.3.14..v0.3.15) - 2025-08-05

### Features

- _(pr-create)_ Add base branch to checkout ([`d280bfe`](https://github.com/getdevopspro/github-actions/commit/d280bfebfcbe35fa5b26b0e9bc3730180655469c))

## [v0.3.14](https://github.com/getdevopspro/github-actions/compare/v0.3.13..v0.3.14) - 2025-07-29

### Refactor

- Name source code artifact name ([`5883c4f`](https://github.com/getdevopspro/github-actions/commit/5883c4f9e513c368df95f3ea2a6022a7cc241b19))

## [v0.3.13](https://github.com/getdevopspro/github-actions/compare/v0.3.12..v0.3.13) - 2025-07-29

### Bug Fixes

- Use secret ([`46c72cc`](https://github.com/getdevopspro/github-actions/commit/46c72cc4b0ce60a19d68e5f6d0d9167604a352e7))

## [v0.3.12](https://github.com/getdevopspro/github-actions/compare/v0.3.11..v0.3.12) - 2025-07-29

### Features

- Add docker login to post steps ([`dac4916`](https://github.com/getdevopspro/github-actions/commit/dac4916e6ff3cd04ab0d7cb549d14cefc8cbb3e8))

## [v0.3.11](https://github.com/getdevopspro/github-actions/compare/v0.3.10..v0.3.11) - 2025-07-29

### Bug Fixes

- Use literal commands ([`505c362`](https://github.com/getdevopspro/github-actions/commit/505c362beb3af70705b5c4d44abe63f6247d30ee))

## [v0.3.10](https://github.com/getdevopspro/github-actions/compare/v0.3.9..v0.3.10) - 2025-07-29

### Bug Fixes

- Use failure when skip ([`98b08af`](https://github.com/getdevopspro/github-actions/commit/98b08af26fc4aa1e2c33636d827b99bbaa32c687))

## [v0.3.9](https://github.com/getdevopspro/github-actions/compare/v0.3.8..v0.3.9) - 2025-07-29

### Features

- Add default tags ([`03b35f3`](https://github.com/getdevopspro/github-actions/commit/03b35f3aed550788cb3c683238e093f967b2c4d7))

## [v0.3.8](https://github.com/getdevopspro/github-actions/compare/v0.3.7..v0.3.8) - 2025-07-29

### Features

- Add gha cache ([`79c94f5`](https://github.com/getdevopspro/github-actions/commit/79c94f59b1c6badcc10a16532bafe55e280dc5a2))

## [v0.3.7](https://github.com/getdevopspro/github-actions/compare/v0.3.6..v0.3.7) - 2025-07-29

### Features

- Add long sha ([`deaf886`](https://github.com/getdevopspro/github-actions/commit/deaf8863fbc0b182cfc8b0f29522ac19b895bfd3))

## [v0.3.6](https://github.com/getdevopspro/github-actions/compare/v0.3.5..v0.3.6) - 2025-07-29

### Features

- Add docker login to post steps ([`e63717c`](https://github.com/getdevopspro/github-actions/commit/e63717cccb80f47834ac4d46dc8ed8a412ac5172))

## [v0.3.5](https://github.com/getdevopspro/github-actions/compare/v0.3.4..v0.3.5) - 2025-07-29

### Features

- Add platform env ([`fb1d287`](https://github.com/getdevopspro/github-actions/commit/fb1d2870439700e288a2d9a6f4ee4b70e2f91c17))

## [v0.3.4](https://github.com/getdevopspro/github-actions/compare/v0.3.3..v0.3.4) - 2025-07-29

### Bug Fixes

- Add bake file ([`b164639`](https://github.com/getdevopspro/github-actions/commit/b1646390c181b5327330745acb710a3e7d911568))

## [v0.3.3](https://github.com/getdevopspro/github-actions/compare/v0.3.2..v0.3.3) - 2025-07-28

### Bug Fixes

- Set action source ([`298d6e3`](https://github.com/getdevopspro/github-actions/commit/298d6e360ae07d7348455a94cdd05f22588412e2))

## [v0.3.2](https://github.com/getdevopspro/github-actions/compare/v0.3.1..v0.3.2) - 2025-07-28

### Refactor

- Set action path ([`7cec0f8`](https://github.com/getdevopspro/github-actions/commit/7cec0f8b153bab8ec973d8151aa2dae8242ca1b3))

## [v0.3.1](https://github.com/getdevopspro/github-actions/compare/v0.3.0..v0.3.1) - 2025-07-28

### Refactor

- Update same repo action path ([`43fc5bf`](https://github.com/getdevopspro/github-actions/commit/43fc5bf05c94c38ebcd2b1cf45f83bba2f32f9d5))

## [v0.3.0](https://github.com/getdevopspro/github-actions/compare/v0.3.0-prerelease..v0.3.0) - 2025-07-28

### Features

- Add multi runner docker bake builds ([`07b1512`](https://github.com/getdevopspro/github-actions/commit/07b151272d12b9925d04d985ee5673f48f12af78))
- Add command action ([`4dec44b`](https://github.com/getdevopspro/github-actions/commit/4dec44b66f5555932d15f11e9f0ded4ed8a4fc93))

### Refactor

- Use multi runner pr ([`467185e`](https://github.com/getdevopspro/github-actions/commit/467185eb0020d5c98e2b17154cd2da09b7f93c8a))

## [v0.3.0-prerelease](https://github.com/getdevopspro/github-actions/compare/v0.2.22..v0.3.0-prerelease) - 2025-07-28

### Refactor

- _(bake)_ [**breaking**] Rename registry image input ([`a83d26c`](https://github.com/getdevopspro/github-actions/commit/a83d26c9e9b9305044bc8d289d8922d631452cc8))

## [v0.2.22](https://github.com/getdevopspro/github-actions/compare/v0.2.21..v0.2.22) - 2025-07-25

### Refactor

- _(pull-request)_ Remove unneeded env vars ([`10e2ab0`](https://github.com/getdevopspro/github-actions/commit/10e2ab09e2f8ab0b6e6facc7b2bf5c945c9d8381))

## [v0.2.21](https://github.com/getdevopspro/github-actions/compare/v0.2.20..v0.2.21) - 2025-07-25

### Refactor

- Use read for content in pull-request ([`f80b4ee`](https://github.com/getdevopspro/github-actions/commit/f80b4eef2551e5beb2c81d0e6a6358779c86ecba))
- _(release)_ Allow explicit command pre build ([`a818204`](https://github.com/getdevopspro/github-actions/commit/a81820452210e9fac3d4063c726845afb64f9f3d))
- _(pull-request)_ Allow explicit command pre build ([`5a535cf`](https://github.com/getdevopspro/github-actions/commit/5a535cf42a74e9cb0a9c8944751f6d76e61d43ac))
- Add more steps to release ([`a0ac39f`](https://github.com/getdevopspro/github-actions/commit/a0ac39f7d5bb53c00aa30b482f584e74eeb46a1e))
- Add more steps to pull-request ([`695e02a`](https://github.com/getdevopspro/github-actions/commit/695e02a72846e06baa18f8cfb94ba1730a829a64))

### Miscellaneous Tasks

- Update versions in pull request ([`ffc2a4e`](https://github.com/getdevopspro/github-actions/commit/ffc2a4e3576566814788d54567fcb5ffbaf8b0d3))

## [v0.2.20](https://github.com/getdevopspro/github-actions/compare/v0.2.19..v0.2.20) - 2025-07-24

### Features

- Add pull-request action ([`c9e9057`](https://github.com/getdevopspro/github-actions/commit/c9e90573a3fc67354e231572d0de90e9ab1c2730))

## [v0.2.19](https://github.com/getdevopspro/github-actions/compare/v0.2.18..v0.2.19) - 2025-07-01

### Bug Fixes

- _(pr-create)_ Set branch name ([`119a917`](https://github.com/getdevopspro/github-actions/commit/119a9177764eb7fdc9df46455bac5ffa1afa49d0))

## [v0.2.18](https://github.com/getdevopspro/github-actions/compare/v0.2.17..v0.2.18) - 2025-07-01

### Refactor

- Fix pr-create workflow ([`25f3501`](https://github.com/getdevopspro/github-actions/commit/25f35018eb335fcd03702d53dfd92db5670486b2))

## [v0.2.17](https://github.com/getdevopspro/github-actions/compare/v0.2.16..v0.2.17) - 2025-07-01

### Bug Fixes

- Set key name ([`b5e3574`](https://github.com/getdevopspro/github-actions/commit/b5e3574a2e77ffcffd25518106fb3775cf1e7aaa))

## [v0.2.16](https://github.com/getdevopspro/github-actions/compare/v0.2.15..v0.2.16) - 2025-07-01

### Refactor

- Convert pr-create to workflow ([`678579c`](https://github.com/getdevopspro/github-actions/commit/678579cc85ddb88cb6944c4e08a74b45cdde5f1d))

## [v0.2.15](https://github.com/getdevopspro/github-actions/compare/v0.2.14..v0.2.15) - 2025-07-01

### Features

- _(pr-create)_ Set command as required ([`fe17f5d`](https://github.com/getdevopspro/github-actions/commit/fe17f5dc2cdc2816786451214f5a6068ef130f3d))

## [v0.2.14](https://github.com/getdevopspro/github-actions/compare/v0.2.13..v0.2.14) - 2025-07-01

### Features

- Add pr-create composite action ([`ec42d90`](https://github.com/getdevopspro/github-actions/commit/ec42d909bb47f40170e40de92480f15552b892ff))

## [v0.2.13](https://github.com/getdevopspro/github-actions/compare/v0.2.12..v0.2.13) - 2025-05-22

### Features

- Add option to free space in release ([`bb78092`](https://github.com/getdevopspro/github-actions/commit/bb780920f90e1b812c24a3e40616bee964ef378f))

## [v0.2.12](https://github.com/getdevopspro/github-actions/compare/v0.2.11..v0.2.12) - 2025-05-09

### Bug Fixes

- Push when only tag ([`b49b883`](https://github.com/getdevopspro/github-actions/commit/b49b883ea24be91d39d772f41eb2cf8b6de298f3))

## [v0.2.11](https://github.com/getdevopspro/github-actions/compare/v0.2.10..v0.2.11) - 2025-05-09

### Refactor

- Do not require files to be added by git ([`26476b1`](https://github.com/getdevopspro/github-actions/commit/26476b15f37e3890f5734a1810b7ae6de2cc463a))

## [v0.2.10](https://github.com/getdevopspro/github-actions/compare/v0.2.9..v0.2.10) - 2025-05-09

### Bug Fixes

- Handle empty commits ([`938aec5`](https://github.com/getdevopspro/github-actions/commit/938aec583c3ea9adfa27aaef6aa6ddc58d15c8e5))

## [v0.2.9](https://github.com/getdevopspro/github-actions/compare/v0.2.8..v0.2.9) - 2025-05-09

### Features

- _(bake)_ Add image name env var ([`13bca3b`](https://github.com/getdevopspro/github-actions/commit/13bca3bd2ad52fab4e5bb467aecbabe6b6667a06))

## [v0.2.8](https://github.com/getdevopspro/github-actions/compare/v0.2.7..v0.2.8) - 2025-05-09

### Features

- Add docker qemu to release action ([`9cf9a20`](https://github.com/getdevopspro/github-actions/commit/9cf9a204152c451c314aa179843eb4308bbfd21a))

## [v0.2.6](https://github.com/getdevopspro/github-actions/compare/v0.2.5..v0.2.6) - 2025-05-09

### Refactor

- Change github org ([`162b5ce`](https://github.com/getdevopspro/github-actions/commit/162b5ce516a51aa24e82b4698689ca99e9cb3cfb))

## [v0.2.5](https://github.com/getdevopspro/github-actions/compare/v0.2.4..v0.2.5) - 2025-01-09

### Bug Fixes

- _(release)_ Add package lock option ([`2867a22`](https://github.com/getdevopspro/github-actions/commit/2867a220b34223d995541062c7fc775c1b9d131d))

## [v0.2.4](https://github.com/getdevopspro/github-actions/compare/v0.2.3..v0.2.4) - 2025-01-09

### Features

- _(version-file)_ Add package lock option ([`0dbf258`](https://github.com/getdevopspro/github-actions/commit/0dbf258933fd6e4103a39119d352dd1639467898))

### Refactor

- Make git add files required ([`2ee28d9`](https://github.com/getdevopspro/github-actions/commit/2ee28d94dd5083d7094c4c7a50f94986bda48f11))

## [v0.2.3](https://github.com/getdevopspro/github-actions/compare/v0.2.2..v0.2.3) - 2025-01-03

### Refactor

- Use capitalization in step names ([`5c12666`](https://github.com/getdevopspro/github-actions/commit/5c126663bba7069f3bf529ba0030050b44a059e3))

## [v0.2.2](https://github.com/getdevopspro/github-actions/compare/v0.2.1..v0.2.2) - 2024-12-30

### Features

- Add bake set default values ([`1fb4918`](https://github.com/getdevopspro/github-actions/commit/1fb49186ff0f0c164b6f9904b460f942cd090af1))

## [v0.2.1](https://github.com/getdevopspro/github-actions/compare/v0.2.0..v0.2.1) - 2024-12-30

### Bug Fixes

- Add bake set and push to release workflow ([`e654dfc`](https://github.com/getdevopspro/github-actions/commit/e654dfc5f8db6a80a80174104c0fdc3167860ae4))

## [v0.2.0](https://github.com/getdevopspro/github-actions/compare/v0.1.2..v0.2.0) - 2024-12-30

### Features

- Add bake set ([`88aba2f`](https://github.com/getdevopspro/github-actions/commit/88aba2f4e155ea114691f14cedaf044590c5f15f))

## [v0.1.2](https://github.com/getdevopspro/github-actions/compare/v0.1.1..v0.1.2) - 2024-12-26

### Features

- _(release)_ Add version output ([`66410dc`](https://github.com/getdevopspro/github-actions/commit/66410dcd8038257cc7131f3a24b11d3afd587879))

## [v0.1.1](https://github.com/getdevopspro/github-actions/compare/v0.1.0..v0.1.1) - 2024-12-24

### Bug Fixes

- _(version)_ Use quotes for justfile ([`d9ce9c8`](https://github.com/getdevopspro/github-actions/commit/d9ce9c83d8f948f027b9bf38b5524a4ee6a91bb5))

## [v0.1.0](https://github.com/getdevopspro/github-actions/compare/v0.0.23..v0.1.0) - 2024-12-24

### Refactor

- Use github action to install just ([`8c92f83`](https://github.com/getdevopspro/github-actions/commit/8c92f834f73dfbdab151fd80c6d121369746db02))
- _(version)_ Use value from input as file names ([`bf3bec2`](https://github.com/getdevopspro/github-actions/commit/bf3bec20cf3acc6c829e7986dd1c91adf08849a0))

## [v0.0.23](https://github.com/getdevopspro/github-actions/compare/v0.0.22..v0.0.23) - 2024-12-24

### Features

- _(release)_ Add just hooks ([`be9ea1a`](https://github.com/getdevopspro/github-actions/commit/be9ea1a7f0266bd55548de4be1452d25a3a1061b))

## [v0.0.22](https://github.com/getdevopspro/github-actions/compare/v0.0.21..v0.0.22) - 2024-12-24

### Features

- _(buildx-bake)_ Add var to set extra bake files ([`0761bdd`](https://github.com/getdevopspro/github-actions/commit/0761bddd70ddda127e9a45de522a564211f003d9))

### Refactor

- _(release)_ Convert node release to a generic release workflow ([`f7ad8d2`](https://github.com/getdevopspro/github-actions/commit/f7ad8d27c1484d2900e6b8fc8128ebacb4cc757d))

## [v0.0.21](https://github.com/getdevopspro/github-actions/compare/v0.0.20..v0.0.21) - 2024-12-24

### Bug Fixes

- Add correct target ([`edd6839`](https://github.com/getdevopspro/github-actions/commit/edd683900b533ad5a3724f734da28af6f9b179cf))

## [v0.0.20](https://github.com/getdevopspro/github-actions/compare/v0.0.19..v0.0.20) - 2024-12-24

### Bug Fixes

- Use correct target ([`64a530e`](https://github.com/getdevopspro/github-actions/commit/64a530eb4bc68f8d79f2cadc7f6a2f230c058b31))

### Refactor

- Set default registry username ([`99cbc03`](https://github.com/getdevopspro/github-actions/commit/99cbc03588cbc7b5c06b8041d3e6d4d5cdc2cec1))

## [v0.0.19](https://github.com/getdevopspro/github-actions/compare/v0.0.18..v0.0.19) - 2024-12-24

### Bug Fixes

- Set registry pass as secret ([`a8dbbeb`](https://github.com/getdevopspro/github-actions/commit/a8dbbeb4477bc799f2daf5fb364cd4d48d041d0f))

## [v0.0.18](https://github.com/getdevopspro/github-actions/compare/v0.0.17..v0.0.18) - 2024-12-24

### Refactor

- Set username and pass default values ([`8889711`](https://github.com/getdevopspro/github-actions/commit/8889711c87b9880836c4fa2d5ca5a731b9387b1d))

## [v0.0.17](https://github.com/getdevopspro/github-actions/compare/v0.0.16..v0.0.17) - 2024-12-23

### Refactor

- Add meta tags ([`c569b65`](https://github.com/getdevopspro/github-actions/commit/c569b652b0d03970f4e4a28c675c58f279645e74))

## [v0.0.16](https://github.com/getdevopspro/github-actions/compare/v0.0.15..v0.0.16) - 2024-12-23

### Bug Fixes

- Remove unneeded id ([`44110a8`](https://github.com/getdevopspro/github-actions/commit/44110a8fc14c6e12a7d6aa5aeec2a316cdabde7c))
- Set bake target ([`2d3ef38`](https://github.com/getdevopspro/github-actions/commit/2d3ef38cb57a1c6b090730c9bf0cddb329ac0b8e))

## [v0.0.15](https://github.com/getdevopspro/github-actions/compare/v0.0.14..v0.0.15) - 2024-12-23

### Bug Fixes

- Remove unneeded id ([`cc95dfa`](https://github.com/getdevopspro/github-actions/commit/cc95dfad5a26cd13c813ad523158d7ad3a54d029))

## [v0.0.14](https://github.com/getdevopspro/github-actions/compare/v0.0.13..v0.0.14) - 2024-12-23

### Features

- Set default image name ([`39a433c`](https://github.com/getdevopspro/github-actions/commit/39a433cbe292389b66e2c8279c52fa6ba5e77b43))

## [v0.0.12](https://github.com/getdevopspro/github-actions/compare/v0.0.11..v0.0.12) - 2024-12-23

### Features

- Add release git push action ([`3e61665`](https://github.com/getdevopspro/github-actions/commit/3e616651e23e39366bbec96d5f20be1f2e6446ef))

### Refactor

- Use release git push action ([`b814e62`](https://github.com/getdevopspro/github-actions/commit/b814e6292c27fb012024e3c8d1220b2d1cc48f21))

## [v0.0.10](https://github.com/getdevopspro/github-actions/compare/v0.0.9..v0.0.10) - 2024-12-23

### Refactor

- Use local action ([`3bc5911`](https://github.com/getdevopspro/github-actions/commit/3bc5911a5cfb13319d55fa611bb713c9bfd974ab))

## [v0.0.9](https://github.com/getdevopspro/github-actions/compare/v0.0.8..v0.0.9) - 2024-12-23

### Features

- Add node release workflow ([`0f6a765`](https://github.com/getdevopspro/github-actions/commit/0f6a7656eca56c85c3df6085c7cecdef9d0e32a1))

### Refactor

- Rename buildx bake action ([`63a6f52`](https://github.com/getdevopspro/github-actions/commit/63a6f523a7dbc2d2a6738e9f2eb5717da77b2c76))

## [v0.0.8](https://github.com/getdevopspro/github-actions/compare/v0.0.7..v0.0.8) - 2024-12-23

### Features

- Add buildx bake action ([`28402bb`](https://github.com/getdevopspro/github-actions/commit/28402bb6ea49a55d5128de70fa8c790290735670))

## [v0.0.7](https://github.com/getdevopspro/github-actions/compare/v0.0.6..v0.0.7) - 2024-12-23

### Features

- Add buildx bake workflow ([`5be6f0c`](https://github.com/getdevopspro/github-actions/commit/5be6f0cb2989e6de7c26a37ea45863a7d5178cd6))

## [v0.0.6](https://github.com/getdevopspro/github-actions/compare/v0.0.5..v0.0.6) - 2024-12-23

### Miscellaneous Tasks

- Add missing inputs ([`3ec535e`](https://github.com/getdevopspro/github-actions/commit/3ec535e77c258f1216c3d6081bbcb4a3192442d0))

## [v0.0.5](https://github.com/getdevopspro/github-actions/compare/v0.0.4..v0.0.5) - 2024-12-23

### Bug Fixes

- Use conditional ([`872da45`](https://github.com/getdevopspro/github-actions/commit/872da4515f1a9af270a68596998c330da3d173ec))

## [v0.0.4](https://github.com/getdevopspro/github-actions/compare/v0.0.3..v0.0.4) - 2024-12-23

### Refactor

- Use dash in input names ([`0a7b0c9`](https://github.com/getdevopspro/github-actions/commit/0a7b0c96cdb1faacf8a66a9f9efe2f9ae12b7b13))

### Miscellaneous Tasks

- Add release pipeline ([`9c3e311`](https://github.com/getdevopspro/github-actions/commit/9c3e3113d5262f0fa5ac990ccae42bd60f6e1570))

## [v0.0.3](https://github.com/getdevopspro/github-actions/compare/v0.0.2..v0.0.3) - 2024-12-23

### Features

- Add script version ([`73da62a`](https://github.com/getdevopspro/github-actions/commit/73da62a2916c2bc6dce7c535d72db41181c46eca))

### Refactor

- Use lower case for inputs ([`f53831d`](https://github.com/getdevopspro/github-actions/commit/f53831d7919e6bfc4618526f4c4259ffd6b049ac))

## [v0.0.2](https://github.com/getdevopspro/github-actions/compare/v0.0.1..v0.0.2) - 2024-12-17

### Features

- Add promote and golint workflows ([`492ed35`](https://github.com/getdevopspro/github-actions/commit/492ed352beffd37a98809583a6d1668c477f4bbd))

## v0.0.1 - 2024-12-17

### Features

- Add release version action ([`39d8d20`](https://github.com/getdevopspro/github-actions/commit/39d8d2075390c8dce07f4fdee21814069c44d2ec))
- Add license ([`67cb1c9`](https://github.com/getdevopspro/github-actions/commit/67cb1c9ec5b91e36a38368545484ad69153d5ff0))
