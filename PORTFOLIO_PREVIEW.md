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
