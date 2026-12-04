# Release Git State

Reports whether a release tag is on the remote at the expected commit, and which moving image tags the release may take.

Use it after the step that pushes a release, with `if: always()`, and make the steps that publish under the release's name, such as image promotion and the GitHub release, depend on its `published` output instead of on the push step. A release that was pushed is then finished when the run was cancelled or is re-run, and a release that was not pushed publishes nothing. It reports `published: false` when `tag` or `commit-sha` is empty, which means the release was not created, and when the tag is missing or at another commit. It fails when the remote cannot be read after retries or its outputs cannot be written, so that a release that may be on the remote does not end in a successful job that skipped its promotion. Pass `token` when the checkout kept no credentials.

`tag-latest`, `tag-major` and `tag-minor` are `false` when a newer final release tag (`<prefix>X.Y.Z`) exists on the remote: any newer one, one with the same major version, or one with the same major and minor version. Pass them to [Buildx Bake Promote](../../buildx-bake/promote/README.md) so that a release finished late does not take `latest`, `X` or `X.Y` back from a newer one. The prefix is `tag` without `version`.

`tag-branch` is `true` when the release is published and is the newest release of its branch: `tag-latest` is `true`, or `branch` on the remote still points to `commit-sha`. The second case covers a maintenance branch, whose newest release is not the newest version. Use it for image tags named after the branch, such as `main`. Without `branch`, only the newest release takes them.

```yaml
steps:
  - id: push
    uses: getdevopspro/github-actions/release/git-push@v15.0.0
    with:
      version: 1.2.3
  - id: state
    if: always()
    uses: getdevopspro/github-actions/release/git-state@v15.0.0
    with:
      tag: ${{ steps.push.outputs.tag }}
      commit-sha: ${{ steps.push.outputs.commit-sha }}
      version: 1.2.3
      branch: ${{ github.ref_name }}
  - if: always() && steps.state.outputs.published == 'true'
    run: echo "Publish what the tag names"
```
