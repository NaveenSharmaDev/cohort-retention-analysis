# Rollback Evidence / Procedure
1. Identify the last passing GitHub Actions commit.
2. Run `git revert <commit_sha>`.
3. Push the revert.
4. Confirm CI passes.
5. Regenerate outputs and compare validation results.
Raw source data is never overwritten by the transformation pipeline.
