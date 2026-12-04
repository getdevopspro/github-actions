# Buildx Bake Promote

Promotes existing image manifests to release tags.

Use this action when a build has already produced immutable manifest digests and a release workflow needs to add semantic tags such as `1.2.3`, `1.2`, `1`, and `latest`.

```yaml
steps:
  - uses: getdevopspro/github-actions/buildx-bake/promote@v15.0.0
    with:
      version: 1.2.3
      image-digests: ${{ needs.build.outputs.image-digests }}
      registry-password: ${{ secrets.GITHUB_TOKEN }}
```

Once it has started, the action finishes even when the run is cancelled, so that a release is not left with some of its images or tags promoted. Set `tag-latest`, `tag-major` or `tag-minor` to `false` to leave those tags where they are, for example with the outputs of [Release Git State](../../release/git-state/README.md) when a newer release exists.
