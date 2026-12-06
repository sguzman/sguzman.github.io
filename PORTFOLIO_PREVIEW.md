# Portfolio renewal preview

This branch builds an isolated Hugo design preview at /portfolio-preview/. It uses four examples from the existing public spotlight data. Those examples illustrate layout, not a final editorial selection or independently verified claims. No new private data source or credentials are required. The existing homepage and project URLs remain unchanged.

The preview workflow builds and uploads an artifact only; it has read-only repository permissions and no deployment step. The production workflow is unchanged. Preview CI pins Hugo 0.171.0 and Dart Sass 1.97.3 (official release archive SHA-256 verified against GitHub asset metadata). No npm dependency.

Next: verify the build, review responsive layout, then add a versioned explicit public-content schema and reviewed project exhibits. Never publish private catalog exports or unapproved media. Do not merge or deploy this design preview before release review.

## Build correction
Initial run [47537944110](https://github.com/sguzman/sguzman.github.io/actions/runs/47537944110) failed in the existing Coder theme's Sass compilation: Hugo 0.171.0 no longer has the embedded LibSass path. Add checksum-verified standalone Dart Sass. Prior production success run 26790813082 exists, but logs expired (410); no older toolchain version inferred. Corrected build pending. Main and production workflow remain unchanged; align the production build toolchain only at release review.

Second run [47538559446](https://github.com/sguzman/sguzman.github.io/actions/runs/47538559446): Dart Sass download, SHA-256 and executable version passed, theme SCSS compiled with deprecation warnings. Hugo then rejected removed site.Data accessor. Reviewed all 13 existing site-level layout overrides for Data references; float.html used site.Data.font_selector. Replace it with hugo.Data.font_selector; retain taxonomy page .Data.Plural, which is a different interface. No theme rewrite or production changes. Build pending.

## Case-study navigation
Successful baseline preview [47541437652](https://github.com/sguzman/sguzman.github.io/actions/runs/47541437652), artifact 15941303146. Added four linked example detail pages using only already-public spotlight data and a reusable fail-closed shortcode. These demonstrate purpose, technical approach, tags, source and limitations; no invented results or media. New generated-page checks cover all four detail routes. Visual/browser QA still pending. Main remains untouched.

## Browser QA
Case-study build [47541967133](https://github.com/sguzman/sguzman.github.io/actions/runs/47541967133) passed; artifact 15941891965 downloaded and extracted in the agent environment. Local browser navigation was blocked by administrator policy, so no rendered visual or responsive result was claimed. Added CI Chrome screenshot and DOM overflow checks for 5 routes at 2 viewport widths, plus parsed forward/return links. Screenshots are browser viewport captures, not full-page captures. Uses runner-installed browser and Python standard library HTTP server/parser; no npm. Browser version logged but not pinned. CI pending; screenshot artifact uploaded even if diagnostics fail. No new hosting or deployment.

## Visual inspection and exact viewport correction
Run 47544165480 succeeded (8 parsed links and 10 nominal overflow checks). Actual artifact 15941814852 inspected: desktop overview and detail readable, but oversized title/spacing and mobile floating controls overlapping text. Diagnostic DOM showed nominal 390px Chrome window actually had innerWidth 500px; prior mobile checks cannot establish 390px correctness. Scoped compact layout and relocated floating controls on narrow preview pages. Replaced window-size-only diagnostics with exact Chrome DevTools viewport override and explicit width/height assertions, plus desktop/mobile overview and detail captures. Uses pinned Node runtime built-in WebSocket, no npm install or package dependencies. New validation pending. No production deployment.

## Reviewed text collection
Owner approved the 23 proposed text-only exhibits for this public development branch on 2026-12-05. Exactly the reviewed fields are included; no internal review records, media, private catalog metadata or production deployment. Six featured cards plus the full four-discipline gallery; 23 unique detail routes. Removed only the four temporary demo routes introduced on this branch; existing public /projects/ and homepage remain unchanged. CI validates schema, generated navigation and exact desktop/mobile layout across the overview and all detail routes. New run pending. Text descriptions are not independently reproduced technical results. Production approval and media clearance remain separate.

## Full collection visual QA
Run 47549114215 passed schema, Hugo build, 23 detail routes, 23 forward + 46 return/category + 23 source link checks, and all 48 exact viewport checks. Failed afterward in temporary Chrome profile cleanup (ENOTEMPTY); visual artifact 15944124403 contained 14 PNG captures and 48 viewport records. Inspected desktop/mobile overview and Starbyte desktop detail; inherited justified text creates awkward word spacing and card spacing is too tall. Scoped left-aligned prose and compact cards; robust browser process termination and retry cleanup (cleanup-only error warns; actual test failures still propagate). No additional project claims or media published. Next full CI and user visual review.

## First media batch
Owner authorized the three specifically proposed exhibits. Collatz Hard refined PCB render and Open City R01 plan copied byte-identically from pinned public source revisions, with original license copies and attribution links. Chromalect historical v0.4 palette is source-linked rather than mirrored because of third-party attribution and tall-format readability. No claim of fabricated hardware, runtime city capture or current glyph results. Generated-page checks verify source links, image blob hashes and license copies. Actual visual inspection of the rendered integration pending CI. Production unchanged.

## Featured exhibit completion
First media CI 47553558826 passed. Added three original source-derived SVG diagrams using pinned public Starbyte synthetic test, Lemora formal S rewrite, and Domitra ThermalMass model. Starbyte expected pattern is NOT runtime output; Lemora is an explanatory diagram NOT a novel proof; Domitra analytic curve uses T=45-5 exp(-t/1000), not compiler execution or measurement. Domitra links to its existing public lab. Original source assets remain unchanged, no source repo modifications. Validation distinguishes original byte-identical assets from derived diagrams. All six featured projects now have source-backed exhibits, five with embedded visuals; Chromalect remains source-linked. Rendered QA pending. No deployment.

## Actual site integration (release candidate)
Replaced isolated preview-only navigation with real homepage featured collection and /projects/ discipline gallery. Preserved the original interactive business card, existing resume/contact links, earlier project listing beneath a stable archive anchor, existing project detail routes, and temporary preview detail URLs via Hugo aliases. New exhibits use /work/<slug>/ to avoid collision with existing /projects/ detail routes. The old preview overview remains a development comparison route. CI adds actual homepage/Projects route screenshots and exact viewport tests, verifies featured order, catalog completeness, old preview redirects and archive anchor. No production deployment. New homepage copy broadens the description to software, math, simulation and engineering; no added factual achievements. Build pending.

## Production release approval — 2026-12-05
Owner explicitly approved deploying the validated release candidate a70e0206722f842a1b1c98ccc4f2b21daca37694. CI 47566056109 passed schema, media, 52 viewport checks and canonical/legacy navigation. Production workflow aligned with the successful preview's Hugo 0.171.0, checksummed Dart Sass 1.97.3, validation, browser QA and artifact upload; existing gh-pages deployment retained. Production deployment only after successful tests. Main prior to release: 29197cdbf499b495fc58f5081cf0d5cbf76e5f9a; gh-pages prior to release: bd998ba8779487a9e45b645f21540e8746bb4a18. Rollback via reverting the release changes on main, with previous gh-pages tree available; do not force-push without separate approval. New production build and public URL verification pending.

## Owner QA follow-up
Owner approved visual design, requested removal of earlier project archive, current GitHub avatar favicon, improved editorial selection, reviewed searchable older projects and honest completion percentages. Removed archive from Projects UI (existing legacy URLs retained pending separate publication/privacy audit); replaced site-wide full-text search with explicit 23-entry approved catalog, no repository enumeration, no page body indexing and no external search dependency. Build-time avatar snapshot from verified owner ID 6679733, served locally. No additional older projects or numerical completion claims published yet; admission and completion policy to be decided in private Folio. Production CI pending.

## Repository inventory retirement
Removed the stale unreviewed raw repository listing and duplicate checked-in raw export from the current source tree. Replaced the old data route with a link to the reviewed project catalog. Removed legacy content and metadata for a repository that fails current publication gates, without naming it in public release notes. Historic Git commits and external caches are not erased; further legacy audit remains separate. Existing approved project catalog unchanged. Production CI pending.

## Featured selection deferred
Owner explicitly requested empty Coming soon sections instead of an editorial ranking. Cleared all homepage selection orders, replaced home and discipline feature lists with placeholders, preserved existing 23 searchable approved entries and their canonical detail routes. Search includes a discipline filter and scope-specific completion where assessed. No new catalog entries or featured selections authorized by this change. Preview CI pending.

## Search catalog expansion 01
Adds 20 public-source-reviewed text entries (43 total), no featured orders, no new media, no new completion percentages. Preview only; deployment subject to checks. Existing 23 entries preserved.

## Search catalog expansion 02
Adds 20 reviewed text-only entries (63 total), no new media or featured orders. Preview only. Completion indicators to follow after pinned evidence checks.

## Search catalog expansion 03
Adds 20 reviewed text-only entries (83 total); preserves prior entries, no new media or featured selection. Preview only.

## Search catalog expansion 03 — final tranche
Adds the remaining 28 previously eligible entries, 111 total. Text only, no featured selection. Completion evidence integrated separately; preview only until CI passes.
