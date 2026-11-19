# Selected npm package sources

This catalog identifies the acquisition locations and exact archive bytes used for
all **21 selected release pairs (42 package versions)**. The
[machine-readable catalog](npm-review-v5-source-catalog.json) includes full SHA-256
hashes, version-specific receipt projections and references to retained evidence.
The [frozen selection](npm-review-v5-selected-cases-v2.json) supplies selection roles
and rationale; this catalog does not reopen selection or change any experimental input.

The URL column records successful acquisition locations, including mirrors when
used. The JSON separately retains an official registry URL when the acquisition
receipt supplied one. An official URL is not silently substituted for the actual
mirror download. URLs may subsequently disappear or return different bytes; the
archive SHA-256 identifies the bytes retained for this study. No download is run
by viewing this document.

The catalog contains provenance metadata, not package source or an executable
dataset. Raw receipts referenced under `results/` remain local and are not available
through a Git clone. Receipt hashes and JSON pointers identify those retained
records; the acquisition details needed to read this list are included inline in
the JSON. This list alone is not the full analysis reproduction package.

| Package | State | Version | Recorded download | Archive SHA-256 |
| --- | --- | --- | --- | --- |
| `@emilgroup/discount-sdk` | base | 1.5.0 | [registry.npmjs.org](https://registry.npmjs.org/@emilgroup/discount-sdk/-/discount-sdk-1.5.0.tgz) | `cfd767718d171616f564c4f5496d89b350bca4acb6851901948e1d76be7ed481` |
| `@emilgroup/discount-sdk` | head | 1.5.1 | [registry.npmjs.org](https://registry.npmjs.org/@emilgroup/discount-sdk/-/discount-sdk-1.5.1.tgz) | `032f3222239fa87e2aae53913f2e9c3311be9f6e6035e51a3473d5b133f339f5` |
| `@nx/eslint` | base | 21.4.1 | [registry.npmjs.org](https://registry.npmjs.org/@nx/eslint/-/eslint-21.4.1.tgz) | `ef69bbe11c997cbd4c5bcf6eaa1cd12e8d3d01645327221167045fc375fb9ee6` |
| `@nx/eslint` | head | 21.5.0 | [repo.huaweicloud.com](https://repo.huaweicloud.com/repository/npm/@nx/eslint/-/eslint-21.5.0.tgz) | `e5fcae6a5eaebcf922fe7c139aac19f82aa478a9c3625bbe086dcfb2224db3eb` |
| `@react-native-aria/overlays` | base | 0.3.15 | [registry.npmjs.org](https://registry.npmjs.org/@react-native-aria/overlays/-/overlays-0.3.15.tgz) | `64ee3cf8d2b0dd5012f5c33860c3cced0f17b1ad1aab0d79b015b25691dbdaad` |
| `@react-native-aria/overlays` | head | 0.3.16 | [cdn.npmmirror.com](https://cdn.npmmirror.com/packages/%40react-native-aria%2Foverlays/0.3.16/overlays-0.3.16.tgz) | `883f464d87c8ee0f3353c3c41ef455834e39719194156b7dce6696a5f140ffac` |
| `@semantic-release/npm` | base | 13.1.5 | [registry.npmjs.org](https://registry.npmjs.org/@semantic-release/npm/-/npm-13.1.5.tgz) | `02ce69550da3fbb5d2e1fd4d9d4b8e1046146520aeafb00568da731e7067cdb8` |
| `@semantic-release/npm` | head | 13.2.0 | [registry.npmjs.org](https://registry.npmjs.org/@semantic-release/npm/-/npm-13.2.0.tgz) | `b96e2cc8389dbf40d3c408744e9d2c74247a6723e9a243da77e7b5f8068852ef` |
| `@testing-library/jest-dom` | base | 7.0.0 | [registry.npmjs.org](https://registry.npmjs.org/@testing-library/jest-dom/-/jest-dom-7.0.0.tgz) | `399a1e3846fbed25c3d9a06839a5b7aaafd29586b50b6aa96dd979b35f3f7b53` |
| `@testing-library/jest-dom` | head | 7.0.1 | [registry.npmjs.org](https://registry.npmjs.org/@testing-library/jest-dom/-/jest-dom-7.0.1.tgz) | `8545c1b16bcc0ed4a61954838f2c06c3ba81671f011d49409cec10422532b583` |
| `argparse` | base | 3.0.3 | [registry.npmjs.org](https://registry.npmjs.org/argparse/-/argparse-3.0.3.tgz) | `7c398a6be5639c834c63e9f33e310ec592adbe9dc0d88dce4df3fca50a117051` |
| `argparse` | head | 3.0.4 | [registry.npmjs.org](https://registry.npmjs.org/argparse/-/argparse-3.0.4.tgz) | `564125ffdf5f0f8ef934e89d725b0cf564b45add3f310276fd35a10a996a81e2` |
| `brace-expansion` | base | 1.1.21 | [registry.npmjs.org](https://registry.npmjs.org/brace-expansion/-/brace-expansion-1.1.21.tgz) | `d56cc19743e0521ebe46964412a5a4b247749036de7af3a9f78dd384f58fdb56` |
| `brace-expansion` | head | 1.1.22 | [registry.npmjs.org](https://registry.npmjs.org/brace-expansion/-/brace-expansion-1.1.22.tgz) | `ebb87e60228c95fbac20668052d13ab3bd17c12c76f80d59b720ef1aa871af97` |
| `commander` | base | 15.0.0 | [registry.npmjs.org](https://registry.npmjs.org/commander/-/commander-15.0.0.tgz) | `632c1e039b31e98fa79c4fae5b10a5ffbbf9df0f21c9ffb3d74e95734b30696f` |
| `commander` | head | 15.1.0 | [registry.npmjs.org](https://registry.npmjs.org/commander/-/commander-15.1.0.tgz) | `308f16a324f6d0c889c1a388858868d84e1b4eb4e2bf856caa001f01c1c55bdf` |
| `dotenv` | base | 18.0.9 | [registry.npmjs.org](https://registry.npmjs.org/dotenv/-/dotenv-18.0.9.tgz) | `d3a797ba2dea4970b314e65156703965e83cc5f926ffec6648b9540f9ad5715a` |
| `dotenv` | head | 18.0.10 | [registry.npmjs.org](https://registry.npmjs.org/dotenv/-/dotenv-18.0.10.tgz) | `20a0bc8a1cf06b168161a943ddb0ec557482af479dfa3023db2118399ec0a3b7` |
| `ejs` | base | 7.0.1 | [registry.npmjs.org](https://registry.npmjs.org/ejs/-/ejs-7.0.1.tgz) | `cde66e88cf9012a34f4cd4fa126e9d0cdff1c58e27b2eb383fe70e9a4183609a` |
| `ejs` | head | 7.0.2 | [registry.npmjs.org](https://registry.npmjs.org/ejs/-/ejs-7.0.2.tgz) | `1e77def2bb9a66761aded08e3354b02d92f1b15e791596fd74992fd7bef34adf` |
| `esbuild` | base | 0.28.1 | [registry.npmjs.org](https://registry.npmjs.org/esbuild/-/esbuild-0.28.1.tgz) | `eb8ef756f8299d16d5c8b35678606d715ba29923f500db7b37c181310eed40a5` |
| `esbuild` | head | 0.28.2 | [registry.npmjs.org](https://registry.npmjs.org/esbuild/-/esbuild-0.28.2.tgz) | `e045f94c235c7adc50e77ba2a579c7bec41b496b6b47c3a7845f7c1e19959a88` |
| `eslint-config-prettier` | base | 9.1.0 | [registry.npmjs.org](https://registry.npmjs.org/eslint-config-prettier/-/eslint-config-prettier-9.1.0.tgz) | `73c907366ecd714f031d719d1273a082dea87fe7d9744694e19761e5b50f964d` |
| `eslint-config-prettier` | head | 9.1.1 | [repo.huaweicloud.com](https://repo.huaweicloud.com/repository/npm/eslint-config-prettier/-/eslint-config-prettier-9.1.1.tgz) | `31204fbbc097677d518e1c01d88cf24b491ef29cc8f56d1ef2b81e5ccc8440e2` |
| `globals` | base | 17.13.0 | [registry.npmjs.org](https://registry.npmjs.org/globals/-/globals-17.13.0.tgz) | `15936de26c4d05dd209f3ee5bd4a3303742a1634935b6286327fc86890550602` |
| `globals` | head | 17.14.0 | [registry.npmjs.org](https://registry.npmjs.org/globals/-/globals-17.14.0.tgz) | `f3a6553027bf179810faaf195be033c4aae7b74a9358fd70e6fe16c7a23bf441` |
| `iconv-lite` | base | 0.7.2 | [registry.npmjs.org](https://registry.npmjs.org/iconv-lite/-/iconv-lite-0.7.2.tgz) | `61d46769e71f9235ae4d2f5652e5742e3beb83fb096a9d84247103624e8da03e` |
| `iconv-lite` | head | 0.7.3 | [registry.npmjs.org](https://registry.npmjs.org/iconv-lite/-/iconv-lite-0.7.3.tgz) | `40789b7733e230a0439e07075fe2f37819f4a47ee7115fe17188451fab8e3941` |
| `is` | base | 3.3.0 | [registry.npmjs.org](https://registry.npmjs.org/is/-/is-3.3.0.tgz) | `153c0e6de38b978a0f94e0adcfd923304501b44bd9600db3f6678c1cd753f50a` |
| `is` | head | 3.3.1 | [repo.huaweicloud.com](https://repo.huaweicloud.com/repository/npm/is/-/is-3.3.1.tgz) | `64460493dd468fb4803357baeed6fee87b3628b4dd6c28201e6cd4fa691cea9d` |
| `ky` | base | 2.1.0 | [registry.npmjs.org](https://registry.npmjs.org/ky/-/ky-2.1.0.tgz) | `fbebae87fe4cebeec6e38bb700716158eb92ba0b3ef3a523b7182488d9951a85` |
| `ky` | head | 2.2.0 | [registry.npmjs.org](https://registry.npmjs.org/ky/-/ky-2.2.0.tgz) | `0ec981cc23fc9f4619a61d90646220476dd61f56383cf6d510f469de7908f98a` |
| `ng-ui-library` | base | 1.0.986 | [registry.npmjs.org](https://registry.npmjs.org/ng-ui-library/-/ng-ui-library-1.0.986.tgz) | `5de5f2ffcbe803cf466af3fbb145b455da34bb44e85f0c9c2b5fda18ded1fe6f` |
| `ng-ui-library` | head | 1.0.987 | [registry.npmjs.org](https://registry.npmjs.org/ng-ui-library/-/ng-ui-library-1.0.987.tgz) | `5915a59e34e91b880845ee196b26a44cf8f9617dce180b2d2b8750db9725f6db` |
| `nock` | base | 15.0.5 | [registry.npmjs.org](https://registry.npmjs.org/nock/-/nock-15.0.5.tgz) | `fceb698698fec077e2d1a656b58db7ed5df3fe520526113fe86650d13d1b2a9a` |
| `nock` | head | 15.0.6 | [registry.npmjs.org](https://registry.npmjs.org/nock/-/nock-15.0.6.tgz) | `1b8345108a6d667c5fe9fa34851ec39b4771f310cfae5243db33d331d4179bf4` |
| `ora` | base | 9.4.1 | [registry.npmjs.org](https://registry.npmjs.org/ora/-/ora-9.4.1.tgz) | `6c29a82c18fc7aa83e838c5091e0b3a468846fb6f7866a6814301f6db341661b` |
| `ora` | head | 10.0.0 | [registry.npmjs.org](https://registry.npmjs.org/ora/-/ora-10.0.0.tgz) | `515e665ee74b8ef571618842f757b605eaa54aff072dbbc3956a3157fac1d7bb` |
| `qs` | base | 6.17.0 | [registry.npmjs.org](https://registry.npmjs.org/qs/-/qs-6.17.0.tgz) | `487620f8ece3b44ad77b1b6fb3ec6090a1d8f36aabde505840436a3afc38c23a` |
| `qs` | head | 6.17.1 | [registry.npmjs.org](https://registry.npmjs.org/qs/-/qs-6.17.1.tgz) | `b7405805e2055f9900dd48c42d226ed4ab51f5f43459ba4781c3f6f6763ed3de` |
| `wrap-ansi` | base | 9.0.0 | [registry.npmjs.org](https://registry.npmjs.org/wrap-ansi/-/wrap-ansi-9.0.0.tgz) | `e4310dfb0beffdd424f8a275b8bc5657b00df421e064f7b01171ca71da3d9072` |
| `wrap-ansi` | head | 9.0.1 | [repo.huaweicloud.com](https://repo.huaweicloud.com/repository/npm/wrap-ansi/-/wrap-ansi-9.0.1.tgz) | `d23ae4094f903b6fe394f91f3f6fdd545f8f62e663a291d03ebdeb158a30de63` |

These are static-analysis research artifacts, including harmful releases. A byte
match does not establish benignness, publisher authorization or permission to
redistribute. The catalog does not require installing or executing any package.
