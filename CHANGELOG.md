# Changelog

## [2.2.0](https://github.com/Odalrick/hint/compare/hint-html-v2.1.0...hint-html-v2.2.0) (2026-12-09)


### Features

* **tags:** add page_a, a link that is never to the current page ([#27](https://github.com/Odalrick/hint/issues/27)) ([d27c536](https://github.com/Odalrick/hint/commit/d27c53601497ada2735f4fd91ef724471926e7ed))

## [2.1.0](https://github.com/Odalrick/hint/compare/hint-html-v2.0.0...hint-html-v2.1.0) (2026-11-27)


### Features

* **tags:** add safe_a that refuses a non-web href ([#24](https://github.com/Odalrick/hint/issues/24)) ([66d6e95](https://github.com/Odalrick/hint/commit/66d6e95b006b0563cc9fc4aa6dfa7fec4eeaf301))


### Bug Fixes

* **core:** refuse tag and attribute names that break out of the tag ([#26](https://github.com/Odalrick/hint/issues/26)) ([afa2da5](https://github.com/Odalrick/hint/commit/afa2da5c457848cb222e5b6e7fbda9a6bb0687bb))


### Documentation

* backlog attribute names that break out of their attribute ([#25](https://github.com/Odalrick/hint/issues/25)) ([344aded](https://github.com/Odalrick/hint/commit/344aded7142bb3ea528c0f3fa61ec9655c49a6a5))
* record three tables as evidence for a builder, not a request ([#22](https://github.com/Odalrick/hint/issues/22)) ([4d56bb4](https://github.com/Odalrick/hint/commit/4d56bb45e188efa55586e73ef478d6d6d78ac6f9))

## [2.0.0](https://github.com/Odalrick/hint/compare/hint-html-v1.0.0...hint-html-v2.0.0) (2026-07-16)


### ⚠ BREAKING CHANGES

* **render:** coalesce render_stream to (run, hole) tuples ([#19](https://github.com/Odalrick/hint/issues/19))
* **render:** replace render_html cross-product with a document node ([#18](https://github.com/Odalrick/hint/issues/18))

### Features

* **render:** async streaming driver over render_stream ([#17](https://github.com/Odalrick/hint/issues/17)) ([5c61f5a](https://github.com/Odalrick/hint/commit/5c61f5a2ce1d681e10f82a0cf11c43215eabbe44))
* **render:** replace render_html cross-product with a document node ([#18](https://github.com/Odalrick/hint/issues/18)) ([2964806](https://github.com/Odalrick/hint/commit/296480692b306595697b663a79278ba68abfb197))
* **render:** streaming render with holes (render_stream) ([#14](https://github.com/Odalrick/hint/issues/14)) ([ea2b1f6](https://github.com/Odalrick/hint/commit/ea2b1f6486e12496448a15eb7e36dabbdac1e16a))


### Bug Fixes

* **render:** coalesce render_stream to (run, hole) tuples ([#19](https://github.com/Odalrick/hint/issues/19)) ([8ee3809](https://github.com/Odalrick/hint/commit/8ee3809d70aa97b5dc8c06bbba062b22fb7af6ed))


### Documentation

* correct post-streaming drift; keep design specs in git history ([#20](https://github.com/Odalrick/hint/issues/20)) ([b74fb47](https://github.com/Odalrick/hint/commit/b74fb473a648f37655016103a496e924228277ea))
* correct release-please note now that the release-as pin is gone ([#16](https://github.com/Odalrick/hint/issues/16)) ([d916150](https://github.com/Odalrick/hint/commit/d916150a80a111b7c54e148b6846955590e56b1f))

## 1.0.0 (2026-07-11)


### Features

* **core:** add element tree, render, and render_html ([#3](https://github.com/Odalrick/hint/issues/3)) ([e89ce51](https://github.com/Odalrick/hint/commit/e89ce51a94ffd8801e0626c2ab1c953c63ebc056))
* **core:** void elements take attrs only ([#9](https://github.com/Odalrick/hint/issues/9)) ([1ce8dc8](https://github.com/Odalrick/hint/commit/1ce8dc86b804ea23a3450d18fc4f37fbed90664a))
* extract substrate.html into the hint library (1.0.0) ([96ca9bb](https://github.com/Odalrick/hint/commit/96ca9bbdd8cf46f83f52d7e24875a0317605870b))
* **markdown:** add optional Markdown rendering resolved once ([#5](https://github.com/Odalrick/hint/issues/5)) ([6b1cb0c](https://github.com/Odalrick/hint/commit/6b1cb0c606e4cde6c5e11d90faa5ad6d25fce733))
* **tags:** add the full HTML element vocabulary ([#4](https://github.com/Odalrick/hint/issues/4)) ([f9cca3f](https://github.com/Odalrick/hint/commit/f9cca3f14f11215d5665c5216766a9925a752467))


### Bug Fixes

* address mega-PR review feedback ([#8](https://github.com/Odalrick/hint/issues/8)) ([19bc427](https://github.com/Odalrick/hint/commit/19bc4275935fcd18bc1e5f6acb8f309c1bb21f7a))


### Documentation

* add project CLAUDE.md; remove .PR.md ([#10](https://github.com/Odalrick/hint/issues/10)) ([98b7bcb](https://github.com/Odalrick/hint/commit/98b7bcb48ac07a590076b31f64c36af810cef6e1))
* add README and BACKLOG ([#7](https://github.com/Odalrick/hint/issues/7)) ([5b8ff20](https://github.com/Odalrick/hint/commit/5b8ff201aec0ffb11b939b27e2c47d20e29de96e))
* scaffold hint 1.0.0 extraction mega-PR ([8ec97c7](https://github.com/Odalrick/hint/commit/8ec97c7bd82b17d10c60282106daba8dc4886530))
