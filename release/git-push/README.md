# Release Git Push

Commits release changes, creates the release tag, and pushes both to the repository.

Use this action near the end of a release workflow after version files or changelog files have been updated. It commits the files in `git-add-files` together with the files that earlier steps staged; untracked files are not part of the release. When nothing is staged, it creates and pushes only the tag, and it fails when tracked files changed but none is staged, which usually means a version file is missing from `git-add-files`. No Git hook runs for the commit. The tag is `version-tag-prefix` (default `v`) followed by `version`; use the same prefix for the version calculation, the changelog and the GitHub release. In the Release workflow, `version-tag-prefix` sets it for every step except the changelog, which uses `changelog-version-prefix`.

```yaml
steps:
  - uses: getdevopspro/github-actions/release/git-push@v16.0.0
    with:
      version: 1.2.3
      git-add-files: CHANGELOG.md Makefile
```

Set `push: 'false'` to create the commit and tag in the local checkout only, and `bundle-path` to write a Git bundle, a file that holds the release commit, for another job. The Build workflow does this for a [prepared release](../../.github/workflows/README.md#prepared-releases), and [Release Git Publish](../git-publish/README.md) pushes the result.

The `tag`, `commit-sha`, `source-commit-sha`, `committed` and `tag-created` outputs describe the release. They are set before the push, so a step that runs after a rejected push can still read them, for example [Release Git State](../git-state/README.md).
