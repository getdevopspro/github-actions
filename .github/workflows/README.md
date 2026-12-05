# Reusable Workflows

These workflows are intended to be called with `workflow_call` from another repository or from another workflow in this repository. Use versioned references such as `@v8.3.7` when calling them from external repositories.

`release.self.yml` is intentionally omitted from this catalog because it is this repository's self-release workflow.

All internal action and reusable-workflow calls use GitHub.com's `$/` references to load code from the same repository and exact commit as the workflow containing the call. This includes the cache-test and self-release workflows. External callers continue to use versioned repository references. Custom runners need [Actions runner 2.336.0 or newer](https://github.blog/changelog/2026-07-30-reference-same-repository-actions-with-self-repository-syntax/) for this syntax.

## All Green

File: `all-green.yml`

Wraps the `all-green` composite action as a reusable workflow. Use it when a repository wants one final required check that confirms all other required PR checks have passed.

It accepts the action's `checks-include`, `checks-exclude` and `fail-on-missing-checks` inputs with the same defaults; see [All Green](../../all-green/README.md).

```yaml
jobs:
  all-green:
    uses: getdevopspro/github-actions/.github/workflows/all-green.yml@v16.0.0
```

## Build

File: `build.yml`

Calculates a build version, optionally updates version files, runs configurable pre/post commands, builds Docker images with Buildx Bake, and can publish multi-platform images to a registry.

`pr-checkout` selects the commit built for `pull_request` events: `merge` (default) builds GitHub's merge of the PR into its base branch, and `head` builds the PR head commit. Other events, including `pull_request_target`, keep the default checkout. The full-SHA tags, the `sha-` tag, the `org.opencontainers.image.revision` label and the `commit-sha` output name the commit that was built. Earlier releases tagged and labelled merge builds with the PR head SHA as well; callers that pull PR images by head SHA should set `pr-checkout: head` or use `BUILD_COMMIT_SHA`. In `head` mode, the SemVer bump counts only commits reachable from the PR head.

`version-strategy` accepts `semver` (default) or `calver`. CalVer uses UTC `YYYY.M.PATCH` from Git release tags and preserves this workflow's default `-build` output suffix. `version-semver-previous` and `version-semver-next` apply only to SemVer; `version-output-format` and `version-tag-prefix` apply to both. Strategy-specific inputs use `version-semver-` or `version-calver-` prefixes; there are currently no CalVer-only inputs. Keep the default full-history checkout so all release tags are available. See the [CalVer action](../../release/version/calver/README.md) for the calculation and supported template fields.

Set `version-galaxy: path/to/galaxy.yml` to update Ansible collection metadata included in the build. See [Version File](../../version-file/README.md) for accepted versions and file formats. Use a release containing this input. Set `version-file: path/to/VERSION` to write the bare version into a plain file; the Release workflow accepts the same input.

```yaml
jobs:
  build:
    uses: getdevopspro/github-actions/.github/workflows/build.yml@v16.0.0
    secrets:
      registry-password: ${{ secrets.GITHUB_TOKEN }}
    with:
      bake-file: docker-bake.hcl
      bake-target: build
```

`qemu` defaults to `auto`, skipping setup for a native Docker daemon/target match. Use the strings `'true'` or `'false'` to force or skip setup; force it for foreign execution stages in a native output image.

`cache-mounts` (default `true`), `cache-map` and `dockerfile` are forwarded to the build action. Disable mount persistence when it is unused; provide resolved maps for custom IDs or non-root mounts.

The prepare and image jobs both use `bake-file`. `cache-scope` (default `buildkit`) isolates layer caches by resolved target and platform. `bake-set` forwards newline-separated overrides to the image build; see [Buildx Bake Build](../../buildx-bake/build/README.md) for backend replacement and disabling the cache. Keep image outputs enabled when using this workflow because its merge job requires image digests.

Set `docker-version` or `compose-version` to install a specific Docker CE or Docker Compose release before the Bake prepare and build actions run. Leave them empty to use the runner defaults.

Pre and post command jobs use those same versions by default. Set `pre-docker-version`, `pre-compose-version`, `post-docker-version`, or `post-compose-version` to override them for pre or post jobs.

Pre/post jobs use the fixed names `Pre Step` and `Post Step`. Enabled commands
append their configured `*-name` as a matrix suffix, such as `Post Step (System Tests)`
for `post-test-name: System Tests`. Empty phases keep the fixed name and appear
as skipped. Command steps and report sections retain the configured name.

Set `*-timeout-minutes`, such as `post-test-timeout-minutes: 90`, to fail a hung
command before the job limit. It sets the `timeout-minutes` of the command step,
which runs the command and then uploads its artifact. The default, 360, matches
GitHub's default job timeout, so a larger value has no effect.

Prepare, pre and post commands receive `BUILD_COMMIT_SHA`, the commit the images are built from (the `commit-sha` output). It can differ from `GITHUB_SHA`. Reference it as a shell variable inside the command, for example `post-test-command: ./scripts/test ghcr.io/example/app:$BUILD_COMMIT_SHA`.

Set `sentry-release-package` to name each build for Sentry as `<package>@<version>+<short sha>`. `<version>` is the workflow's `version` output, and `<short sha>` is the first 7 characters of the commit the images are built from (the `commit-sha` output). The package may contain only letters, digits, dots, underscores and hyphens. To name only release builds, pass the package on push events only. The image build receives the name as the `SENTRY_RELEASE` build argument through a Bake `set` override, so a Dockerfile stage that declares `ARG SENTRY_RELEASE` can bake it in, for example with `ENV`; stages that don't declare it ignore it. Declare it as late as possible: the name changes with every commit, so steps after the `ARG` miss the layer cache. The `sentry-release` output carries the same name. To register the release with Sentry, call the [Sentry Release](#sentry-release) workflow after the Release workflow.

The Build workflow enables Git LFS downloads during checkout by default. Set `lfs: false` when the caller does not need Git LFS files.

When `lfs` is enabled, the workflow prints the tracked LFS files and fails before image build if any checked-out file is still an unresolved LFS pointer. Image builds use the uploaded source artifact as a local path context, so the hydrated checkout is what gets baked into the image.

### Prepared releases

Set `release-prepare: true` for the events that release, so the images are built from the commit that the release tag names. The prepare job then:

1. Calculates the release version, once for the run, with `release-version-output-format` (default `{{.Major}}.{{.Minor}}.{{.Patch}}`) in place of `version-output-format`. Both version strategies work.
2. Writes the version into the version files and, with `changelog-enabled: true`, generates the changelog. The `changelog-*` options are the ones the Release workflow has.
3. Commits the files in `git-add-files` and the changelog as `chore: bump version to <tag>`, authored by `git-user-name` and `git-user-email`, and creates the lightweight release tag. When nothing is staged, the tag names the checked-out commit.

The commit and tag stay in the job's checkout; this workflow pushes nothing. The Release call of the same run must publish them: pass it `prepared-release-publish: true` and the `prepared-release` output, and use the same version of both workflows. That workflow pushes the commit and tag after the build and only then promotes the images; see [Publishing a prepared release](#publishing-a-prepared-release). A Release call without these inputs fails when it gets `image-digests`; without images, it would calculate the version again and release a commit of its own, not the one that was built.

The release commit is the commit that is built. `commit-sha`, `BUILD_COMMIT_SHA`, the `org.opencontainers.image.revision` label, the Sentry release name, a full-SHA image tag and a `sha-` image tag name it. `source-commit-sha` is the checked-out commit, which the `type=sha` image tags still name. In pre and post commands, reference images by `$BUILD_COMMIT_SHA`, not by `github.sha`.

The images get the `org.opencontainers.image.version` label with the release version, after the caller's `meta-labels`. They do not get the tags named after the run's ref: the branch or tag name and the full ref, such as `main` and `refs-heads-main`. The Release workflow adds those once the release is pushed, when its call gets `image-digests`. So a release started from a tag no longer gets `latest` from the build either; promotion adds it when the release is the newest. `meta-tags` that the caller adds are pushed with the build as before. Without these tags, Docker Metadata's version, which the `DOCKER_META_VERSION` build argument carries, is the checked-out commit's full SHA instead of the branch or tag name.

The job fails:

- for `pull_request`, `pull_request_target` and `merge_group` events, so set the input only for the events that release;
- when a tracked file changed during release preparation and is not in the release commit, because the build would then hold something the tag does not name: add the file to `git-add-files`;
- when the tag of the calculated version already exists on the remote.

Before it calculates the version, the job removes local tags that are not on the remote. A runner that keeps its workspace still has the tag of a release that was prepared and never pushed, and the next version must not count it.

A release that is prepared and then not published, for example because its branch moved, leaves images whose SHA tags, labels and Sentry release name refer to a commit and version that are not on the remote. Those images get no version tag and no branch tag.

The prepare job runs with the caller's permissions. With `changelog-enabled: true`, the token it generates the changelog with, the caller's or `changelog-token`, needs `pull-requests: read`, because the [changelog action](../../release/changelog/README.md) reads the pull requests. A local wrapper workflow passes on only the permissions it keeps: leave `permissions` out of it, or list `pull-requests: read` in it too. A called workflow can keep or reduce its caller's permissions, but not add to them.

```yaml
jobs:
  build:
    uses: getdevopspro/github-actions/.github/workflows/build.yml@v16.0.0
    with:
      release-prepare: true
      version-justfile: justfile
      git-add-files: justfile
      changelog-enabled: true
  release:
    needs: build
    uses: getdevopspro/github-actions/.github/workflows/release.yml@v16.0.0
    secrets:
      checkout-token: ${{ secrets.REPO_TOKEN }}
    with:
      prepared-release-publish: true
      prepared-release: ${{ needs.build.outputs.prepared-release }}
      git-add-files: justfile
      image-digests: ${{ needs.build.outputs.image-digests }}
      update-release-enabled: true
```

A local wrapper workflow that both a pull-request workflow and a release workflow call must forward the `prepared-release` output, and set `release-prepare` from its own input or from `github.event_name`.

### Baselines

Baseline retrieval is explicitly enabled and independent of reporting or coverage.
Repository scripts own comparisons and thresholds; this workflow supplies files
and provenance through [Build Baseline](../../build/baseline/README.md).

| Input | Default | Purpose |
| --- | --- | --- |
| `baseline-enabled` | `false` | Retrieve a reference artifact once for pre/post commands |
| `baseline-artifact` | Empty | Exact artifact name; required when enabled |
| `baseline-workflow` | `release.yml` | Workflow filename or ID producing that artifact |
| `baseline-allow-ancestor` | `false` | Allow a bounded ancestor fallback marked approximate |

When enabled, prepare validates the artifact name, workflow, and presence of at
least one pre/post command before checkout. It then resolves the reference from
that checkout and event, retrieves the artifact once, and uploads the bundle for
pre/post commands. All of this runs in Prepare on `runner-prepare-default` or
`runner-default`; baseline retrieval does not start a separate job.
See the action's [selection rules](../../build/baseline/README.md#selection).

Add `actions: read` to the caller's permissions **only when baseline retrieval is
enabled**. Prepare inherits caller permissions, including any additional scopes,
even when baseline retrieval is disabled. Command and image jobs retain
`contents: read` and `packages: write`. Report comments independently require
`pull-requests: write` when enabled. Every intermediate calling workflow must
preserve the required scopes. Prepare checks configuration, not live token access.

Pre/post commands receive these environment variables:

- `BASELINE_METADATA`: absolute path to the downloaded `metadata.json`, including
  when no baseline is available; empty when disabled.
- `BASELINE_PATH`: absolute path to downloaded artifact contents; empty when
  disabled or unavailable.

Read metadata `status` before using artifact files. Its `path` is relative to the
metadata directory, so the bundle can move between runners or into containers.
No reference logs informationally; missing runs/artifacts or lookup/download
failures warn and return `unavailable`. Ancestor fallback emits a notice. Bundle
transfer failures fail the affected job. Repository scripts decide whether a
missing baseline prevents their comparison or build.

The workflow downloads the bundle to `runner.temp/build-baseline` and reserves
artifact name `build-baseline-<source-artifact-name>` (one-day retention). Producer
names cannot reuse that artifact name. Use distinct `source-artifact-name` values
for multiple Build calls in one run. Baseline files stay outside the source and
report workspaces. Commands running in containers must mount the bundle
and pass paths valid inside the container. Artifact contents, including any tar
archives, are passed through unchanged for repository scripts to read.

Example inputs for an existing command that reads those environment variables:

```yaml
with:
  baseline-enabled: true
  baseline-artifact: measurement-results
  baseline-workflow: release.yml
  post-checks-command: ./scripts/compare-results
```

Use a release containing these inputs; existing pinned consumers keep their
current behavior until upgraded. A repository script can emit the optional
[coverage comparison fields](../../build/report/publish/README.md#coverage-comparisons)
alongside its results and enable reporting separately.

### Build reports

The `Build Report` job calls the [Build Report action](../../build/report/publish/README.md)
after pre/post commands, including failed commands, and exposes `build-report-url`.
Report sections follow each selected pre/post producer and its configured
`*-name`. Artifact `section_title` can override the title; artifact content
supplies the applicable test, lint, and coverage fields. Clean lint results
remain visible; absent fields are omitted. See the action's
[formats and schema](../../build/report/publish/README.md#report-formats-and-sections)
for custom JSON producers and its [warning policy](../../build/report/publish/README.md#results-and-logging).
The [v1 report contract](../../build/report/publish/FORMAT.md) documents outcomes,
tool failures, lint severity, comparisons, and independent baseline provenance.
Warnings/information do not fail checks; errors, reported tool/policy failures,
and missing/invalid reports remain blocking. Repositories own policy and comparison arithmetic.
It produces combined test, lint, and coverage results. It uses
`runner-report-default`, falling back to `runner-default`, and needs Python 3.10+.

`build-report-enabled` is a boolean and defaults to `false`. Set it to `true` to
report on configured pre/post artifacts, including `checks`, `lint`, `test`,
`test-unit`, `test-coverage`, `test-integration`, and `test-e2e`. Set
`build-report-artifacts` to a newline-separated subset of those artifact names
when other pre/post artifacts contain logs or binaries instead of report data.
Neither artifact configuration nor report options enable reporting by themselves.

Prepare passes each selected artifact's pre/post producer ID and `*-name` to the
report action for every available checks, lint, and test step. For example,
`post-test-name: System Test (post-steps)` names that producer's section for JSON
and native results alike. IDs stay stable when names change; pre and post sections
remain distinct. Tests, lint, and coverage in one artifact stay under its producer.
Commands still generate the result files; configuration never supplies results.

The [Prepare action](../../build/report/prepare/README.md) validates inputs and
builds both pre/post command matrices before checkout and image builds. For
every pre/post step that declares an artifact name or path, a nonempty command,
valid artifact name, and path are required, even when reporting is disabled.
Command-only steps need no artifact fields. When reporting is enabled, prepare
also requires at least one report artifact, rejects duplicate producer names and
collisions with source/report uploads, and verifies that explicit report names
refer to configured producers and selected step names are nonempty. Selecting a
subset does not bypass validation of other pre/post artifact configurations.

Both pre and post commands upload their configured artifacts, including after
command failures but not after a `*-timeout-minutes` timeout. Prepare checks
configuration only; files and report contents are checked after the producing
jobs run.

Every selected artifact must contain supported results. Missing or invalid inputs
fail the report job after it publishes any available results. Publish each result
in one format to avoid counting raw XML and its JSON aggregate twice.

No additional reporting permissions are required when `build-report-enabled`
is `false` (the default), even if optional report inputs are set. When reporting
is enabled, HTML artifacts and job summaries also need no extra `GITHUB_TOKEN`
permissions. Optional features require these caller permissions:

| Caller permission | Required only when |
| --- | --- |
| `pull-requests: write` | `build-report-enabled: true` and `build-report-pr-comment: true`, on `pull_request` events |

PR comments are disabled by default. Coverage comparisons come from artifact
content produced by repository scripts. Prepare inherits caller permissions;
command and image jobs retain `contents: read` and `packages: write`.

The old `build-report-baseline-artifact` and `build-report-baseline-workflow`
inputs are removed. Enable the independent [baseline inputs](#baselines) when
pre/post commands need reference artifacts. Commands compute comparisons and
include them in report JSON; the report job only renders those supplied values.
Custom producer jobs can call Baseline and Report directly; see the
[standalone example](../../build/baseline/README.md#usage).

Example caller enabling report comments. This assumes an existing `make coverage`
target writes Cobertura XML to `build/coverage.xml`.

```yaml
jobs:
  build:
    uses: getdevopspro/github-actions/.github/workflows/build.yml@v16.0.0
    permissions:
      contents: read        # Existing Build requirement
      packages: write       # Existing Build requirement
      pull-requests: write  # Enabled PR report comment
    secrets:
      registry-password: ${{ secrets.GITHUB_TOKEN }}
    with:
      post-test-coverage-command: make coverage
      post-test-coverage-artifact-name: coverage-results
      post-test-coverage-artifact-path: build/coverage.xml
      build-report-enabled: true
      build-report-pr-comment: true
```

Report inputs do not grant permissions; the report job inherits them from its
caller. Every intermediate reusable-workflow calling job must preserve the
required scopes, either by inheriting them or declaring them explicitly. Under
GitHub's [reusable workflow permission rules](https://docs.github.com/en/actions/reference/workflows-and-actions/reusing-workflow-configurations),
a called workflow cannot restore scopes removed by a caller. Remove optional
scopes from the caller when those features are disabled; changing report inputs
does not change an explicit `permissions` block. Fork and repository policies
may restrict access further. Prepare validates artifact configuration, not live
token access.

When adopting a release containing this feature, remove any existing job that
uploads the same `build-report` artifact. Forward a wrapper workflow's report URL
from `jobs.build.outputs.build-report-url`. Existing JSON producers can keep their
local report-generation commands; repositories with JUnit XML can upload that XML
directly. Test commands that only print results need to export a supported report
and configure its artifact name/path before enabling reporting.

## Go Lint

File: `golangci-lint.yml`

Runs GolangCI-Lint with a pinned Go setup. Use it for Go repositories that want a shared lint job without maintaining the boilerplate in each repository. It runs golangci-lint v2, so a repository with a v1 `.golangci.yml` must convert it first with `golangci-lint migrate`.

```yaml
jobs:
  lint:
    uses: getdevopspro/github-actions/.github/workflows/golangci-lint.yml@v16.0.0
```

## Create Pull Request

File: `pr-create.yml`

Checks out a target repository, optionally installs `just`, runs a caller-provided command, and opens or updates a pull request with the resulting changes.

```yaml
jobs:
  sync:
    uses: getdevopspro/github-actions/.github/workflows/pr-create.yml@v16.0.0
    secrets:
      token: ${{ secrets.REPO_TOKEN }}
    with:
      repository: example/project
      command: make update
      title: Automated update
```

## Release

File: `release.yml`

Calculates the release version, updates supported version files, optionally downloads build artifacts, optionally generates a changelog, pushes release commits and tags, and can create or update a GitHub release.

It can instead publish a release that the Build workflow prepared; see [Publishing a prepared release](#publishing-a-prepared-release). A release that promotes images must do that: when `image-digests` is set without `prepared-release-publish: true`, the job fails at its first step, before it checks out, calculates or pushes anything. Without a prepared release, the images are built before the release commit exists, so the tag would name a commit that was not built. To move a caller, see [Release image promotion migration](../../README.md#release-image-promotion-migration).

With changelog generation and prepend enabled, a missing changelog is initialized from the history reachable from `HEAD`. The workflow's `changelog` output and GitHub release body contain only the current release notes; historical sections are kept in the changelog file. The `commit-sha` output is the checked-out commit the release is made from. When the release has changes to commit (version files, the changelog or other `git-add-files`), the tag points to the version-bump commit made on top of it. Only staged files are committed: untracked files are ignored, and the job fails when tracked files changed but none is staged. See the [changelog action](../../release/changelog/README.md) for initial-release and range behavior.

`version-strategy` accepts `semver` (default) or `calver`. Both strategies feed the same version-file, changelog, tag, and release steps. CalVer defaults to UTC `YYYY.M.PATCH`; `version-semver-previous` and `version-semver-next` are SemVer-only inputs. Keep `fetch-depth: 0` and `fetch-tags: true` for a complete tag history, or provide all tags when disabling checkout. Calculation reads repository contents; this workflow retains its existing `contents: write` and `packages: write` permissions for release and image publication. With `changelog-enabled: true`, the changelog token, the caller's or `changelog-token`, also needs `pull-requests: read`; see the [changelog action](../../release/changelog/README.md).

```yaml
jobs:
  release:
    uses: getdevopspro/github-actions/.github/workflows/release.yml@v16.0.0
    secrets:
      checkout-token: ${{ secrets.REPO_TOKEN }}
    with:
      version-makefile: Makefile
      git-add-files: Makefile
      changelog-enabled: true
```

To opt into CalVer, add `version-strategy: calver` to `with:` above. The same input selects CalVer in the Build workflow. Serialize publication in the calling workflow to prevent concurrent releases from choosing the same version.

For an Ansible collection, use `version-galaxy: galaxy.yml` instead of `version-makefile` and include `galaxy.yml` in `git-add-files`. The workflow updates the collection version before creating the release commit and tag; collection packaging and publishing remain separate. See [Version File](../../version-file/README.md) for accepted versions and file formats, and use a release containing this input.

To commit a plain version file with the release, set `version-file: VERSION` and include `VERSION` in `git-add-files`.

### Publishing a prepared release

Set `prepared-release-publish: true` and pass the Build workflow's `prepared-release` output when the Build workflow ran with [`release-prepare`](#prepared-releases). A release that passes `image-digests` requires it. The job then publishes the commit that was built, in this order: it pushes the release commit and tag together, promotes the images, and creates or updates the GitHub release. It calculates no version and runs no repository code. `version`, `commit-sha` and `changelog` come from the prepared release, and `commit-sha` is the commit the tag points to.

The job pushes the prepared commit only when all of the following hold. Otherwise it pushes nothing, promotes nothing and fails with the reason.

- Its SHA is the one the Build workflow reported, and its only parent is the checked-out commit.
- It changes no file other than those in `git-add-files` and, when a changelog was prepared, `changelog-output`. Pass both as in the Build workflow.
- The branch is still at the checked-out commit, and the tag does not exist. The branch is `github.ref_name`, or the default branch for a run that a tag triggered. This also holds for a release without a commit, where only the tag is new.

The checkout keeps no credentials: `checkout-token` is given to the push step only, and the rest of the job uses the workflow token.

Promotion and the GitHub release run only when the tag is on the remote at the release's commit. They read that from the remote, and they run after failures and cancellations too:

| The run stops | State | To continue |
| --- | --- | --- |
| Before the push, such as on a failed build or test | Nothing is published | Re-run the failed jobs to continue with the same version and commit while the artifacts exist (one day), or re-run all jobs to start again |
| At the push, because the branch moved or the tag exists | Branch and tag are unchanged, and no image is promoted | The run of the newer commit releases the changes. If that commit started no run, such as a docs-only commit under `paths-ignore`, start the release workflow by hand; give it a `workflow_dispatch` trigger for this |
| After the push | The commit and tag are on the remote | A cancelled run still promotes the images and updates the GitHub release. After a failure or a lost runner, re-run the failed jobs: the job finds the tag, skips the push and finishes the release |

A release that is finished after a newer one gets its exact version tag only. It does not take `latest`, `X`, `X.Y`, the additional image tags or the GitHub latest-release mark back. The `tag-latest`, `tag-major` and `tag-minor` outputs report this, so that jobs that deploy or move tags after this workflow can skip an older release.

Promotion also adds the image tags named after the run's ref, which the Build workflow leaves off a release's images: the branch or tag name and the full ref, such as `main` and `refs-heads-main`. They go to the newest release of the branch: the release takes them when it is the newest release (`tag-latest`) or when the branch still points to its commit, as on a maintenance branch. A release finished after a newer release of its branch does not take them back. The tags of a release that does not take them keep naming the image of the branch's previous release.

The inputs that calculate a version or change files (`version-*`, `git-user-*` and the changelog options other than `changelog-output`) are not used here; set them on the Build workflow. The release notes are the ones that workflow generated. `make-target-pre-push` and `push-git: false` are refused, and `download-artifact` downloads after the push.

## Sentry Release

File: `sentry-release.yml`

Registers a release with Sentry and associates its commits, so Sentry can show suspect commits and resolve issues in the next release. Call it in its own job after the Release workflow, in the same run, so only released builds are registered.

Pass the `sentry-release` and `commit-sha` outputs of the job that named the artifact, such as the Build workflow's; a calling workflow that wraps the Build workflow forwards both. For a [prepared release](#prepared-releases) both name the release commit, which is on the remote once the Release workflow has pushed it. The registered release is then the one the artifact's events report. The workflow rejects names that Sentry rejects. When the name ends in `+` and 7 to 40 hexadecimal digits, as the Build workflow's does, those digits must start `commit-sha`.

The workflow checks out `commit-sha` with full history and runs [getsentry/action-release](https://github.com/getsentry/action-release) with `set_commits: auto`. When a Sentry repository integration tracks the repository, Sentry reads the commits from it. Otherwise they come from the checked-out history: the commits since the previous release with commits in the same Sentry project, or the latest 20 when there is none or its commit is missing from the history. The release is finalized and no deploy is recorded. The action's telemetry is disabled. Pass a Sentry organization auth token, whose scope is `org:ci`, as the `sentry-auth-token` secret.

A separate job keeps a Sentry failure from failing the Release job or the jobs that need only it. The run still fails, so a [baseline](#baselines) that needs a successful run skips that commit. Re-run a failed registration before the next release: finalizing sets the release date, so a later re-run makes the older release the previous one for the next registration. If the calling workflow cancels in-progress runs of its concurrency group, wait for any running release first, because the re-run cancels it.

```yaml
jobs:
  build:
    uses: getdevopspro/github-actions/.github/workflows/build.yml@v16.0.0
    with:
      sentry-release-package: example-app
      # ...
  release:
    needs: build
    uses: getdevopspro/github-actions/.github/workflows/release.yml@v16.0.0
    # ...
  sentry:
    needs: [build, release]
    uses: getdevopspro/github-actions/.github/workflows/sentry-release.yml@v16.0.0
    secrets:
      sentry-auth-token: ${{ secrets.SENTRY_AUTH_TOKEN }}
    with:
      sentry-org: example-org
      sentry-project: example-app
      sentry-release: ${{ needs.build.outputs.sentry-release }}
      commit-sha: ${{ needs.build.outputs.commit-sha }}
```
