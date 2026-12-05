# Portfolio renewal preview

This branch builds an isolated Hugo design preview at /portfolio-preview/. It uses four examples from the existing public spotlight data. Those examples illustrate layout, not a final editorial selection or independently verified claims. No new private data source or credentials are required. The existing homepage and project URLs remain unchanged.

The preview workflow builds and uploads an artifact only; it has read-only repository permissions and no deployment step. The production workflow is unchanged. The Hugo version currently matches the existing production workflow's latest-version setting; pin it after confirming compatibility.

Next: verify the build, review responsive layout, then add a versioned explicit public-content schema and reviewed project exhibits. Never publish private catalog exports or unapproved media. Do not merge or deploy this design preview before release review.
