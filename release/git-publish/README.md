# Release Git Publish

Pushes a release commit and tag that another job prepared, after checking them.

Use it in the job that holds the token allowed to push to the release branch, when an earlier job created the release commit with [Release Git Push](../git-push/README.md) and `push: 'false'`, so that the commit that was built is the commit that is tagged. The Release workflow uses it to [publish a prepared release](../../.github/workflows/README.md#publishing-a-prepared-release).

The commit arrives in a Git bundle, a file that any job of the run can write as an artifact. The action therefore pushes it only when all of these hold:

- Its SHA equals `commit-sha`, which must come from the preparing job's outputs.
- Its only parent is `expected-source-commit-sha`, the commit checked out in this job.
- It changes only the files in `allowed-files`. Take that list from the calling workflow, not from the preparing job, which may run where earlier jobs left state behind.

Branch and tag are pushed with `git push --atomic`, so both move or neither does:

- When the branch is no longer at `source-commit-sha` or the tag exists at another commit, nothing is pushed and the action fails with the reason.
- When the tag is already on the remote at `commit-sha` and that commit passes the same checks, nothing is pushed and the action succeeds, so a re-run finishes the same release.
- When `commit-sha` equals `source-commit-sha`, no release commit was created and only the tag is new; the bundle and `allowed-files` are not used. The branch must still be at that commit.

Pass the token that may push to the release branch as `token`, and check out with `persist-credentials: false`. The token is then used for this step's Git commands only and is not stored in the checkout, where later steps could read it. No Git hook runs during the action. Once the action has started, a cancelled run does not interrupt the push.

```yaml
steps:
  - uses: actions/checkout@v6
    with:
      fetch-depth: 1
      persist-credentials: false
  - id: checkout
    run: echo "sha=$(git rev-parse HEAD)" >> "$GITHUB_OUTPUT"
  - uses: actions/download-artifact@v8
    with:
      name: release-bundle
      path: ${{ runner.temp }}/release
  - uses: getdevopspro/github-actions/release/git-publish@v15.1.0
    with:
      tag: ${{ needs.prepare.outputs.tag }}
      commit-sha: ${{ needs.prepare.outputs.commit-sha }}
      source-commit-sha: ${{ needs.prepare.outputs.source-commit-sha }}
      expected-source-commit-sha: ${{ steps.checkout.outputs.sha }}
      bundle-path: ${{ runner.temp }}/release/release.bundle
      target-branch: main
      allowed-files: CHANGELOG.md Makefile
      token: ${{ secrets.REPO_TOKEN }}
```
