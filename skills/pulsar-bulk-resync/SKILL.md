---
name: pulsar-bulk-resync
description: Resync a forked repository with a large upstream commit backlog using scripted path filtering, zero-token clean cherry-picks, and area-clustered net-diff porting. Use for bulk upstream resyncs without burning token limits on commit-by-commit replay.
---

# Pulsar Bulk Resync

Sync a large upstream range into a diverged fork without replaying hundreds of conflicting commits one by one.

1. **Establish range and fork boundaries.** Resolve the target upstream ref (e.g. `upstream/main`) and the last synced upstream SHA. Before reading diffs, list intentionally removed features, cut path prefixes/globs, branding substitutions, and local-only modules from repo docs and fork history. Never restore a cut feature or overwrite local product work just because upstream is newer.
2. **Scripted zero-token pre-filter and auto-pick.** Never send raw commit lists to an LLM first:
   - Drop commits that touch only cut paths, missing files, or excluded translations/e2e scenarios and log them as `NA`.
   - Sequentially `git cherry-pick -n` the remaining commits in chronological order, stripping excluded paths; commit clean picks and log empty ones as `PRESENT`. Collect only actual conflicts.
3. **Cluster conflicts by file/area and port by net diff.** Group conflicting commits by surviving file or module instead of replaying each SHA:
   - For pure-upstream files with no local changes, take the compatible net state or apply the cluster's net diff in one pass.
   - For diverged files, inspect the combined intent and apply the relevant fix adapted to local code.
   - Mark commits that depend on unported/deferred rewrites or removed features as `DEFERRED` or `NA` with the blocking reason rather than pulling in unwanted refactors.
   - Squash cohesive area fixes with `(cherry picked from commit <sha>)` references in the commit body.
4. **Conserve quota and verify per area.** Keep mechanical work in scripts, use fast/non-bottlenecked model pools for routine UI/file clusters, and run focused typechecks and unit tests once per touched area rather than after every commit. Finish with changed-file lint, format, typecheck, and affected tests.
5. **Record provenance and watermark.** Leave a complete ledger (`PORTED`, `PRESENT`, `NA`, `DEFERRED`) for every SHA in the range and record the synced upstream watermark SHA so future resyncs diff from there.
