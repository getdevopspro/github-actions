#!/usr/bin/env bash
set -euo pipefail

# Stage the release files, commit them when anything is staged, tag the result,
# and push branch and tag together unless RELEASE_PUSH is false. The Build
# workflow creates the commit without pushing, so the images are built from the
# commit that the Release workflow publishes later.

fail() {
  echo "::error::$*" >&2
  exit 1
}

version="${RELEASE_VERSION-}"
prefix="${RELEASE_TAG_PREFIX-}"
push="${RELEASE_PUSH:-true}"
bundle="${RELEASE_BUNDLE_PATH-}"

if [[ -z "${version}" || "${version}" == *$'\n'* ]]; then
  fail 'version must be a single nonempty line'
fi
if [[ "${push}" != true && "${push}" != false ]]; then
  fail 'push must be true or false'
fi

tag="${prefix}${version}"
if ! git check-ref-format "refs/tags/${tag}"; then
  fail "${tag} is not a valid tag name"
fi

tag_exists() {
  git rev-parse --quiet --verify "refs/tags/${tag}" > /dev/null
}

source_sha="$(git rev-parse --verify HEAD)"

# The file list is split on whitespace, as the git-add-files input documents.
# shellcheck disable=SC2086
git add ${RELEASE_ADD_FILES-}

committed=false
tag_created=false
# Only staged changes make a release commit: untracked or unstaged files are not part of the release.
if git diff --cached --quiet; then
  unstaged="$(git status --porcelain --untracked-files=no)"
  if [[ -n "${unstaged}" ]]; then
    # A changed file that is not staged is usually a version file missing from git-add-files.
    echo '::error::Tracked files changed but none is staged, so the release would be tagged without them. Add the files the release changes to git-add-files:' >&2
    printf '%s\n' "${unstaged}" >&2
    exit 1
  fi
  echo "No changes to commit"
  if tag_exists; then
    echo "Tag ${tag} already exists"
  else
    if [[ "${push}" == true ]]; then
      echo "Creating and pushing tag ${tag}"
    else
      echo "Creating tag ${tag}"
    fi
    git tag -- "${tag}"
    tag_created=true
  fi
else
  if tag_exists; then
    fail "Tag ${tag} already exists, so the release commit was not created"
  fi
  echo "Committing changes"
  # Pass the identity for this commit only, so it does not stay in the repository configuration.
  # No hooks: the commit must hold the staged files and nothing a hook left in the checkout adds.
  git -c "user.name=${RELEASE_USER_NAME-}" -c "user.email=${RELEASE_USER_EMAIL-}" -c core.hooksPath=/dev/null \
    commit --quiet -m "chore: bump version to ${tag}" -m "[skip ci]"
  git tag -- "${tag}"
  committed=true
  tag_created=true
fi

commit_sha="$(git rev-parse --verify "refs/tags/${tag}^{commit}")"

if [[ -n "${bundle}" && "${committed}" == true ]]; then
  mkdir -p "$(dirname "${bundle}")"
  # Only the release commit: the job that publishes it already has the source commit.
  git bundle create --quiet "${bundle}" "refs/tags/${tag}" "^${source_sha}"
fi

# Report before pushing: a caller that checks the remote after a rejected or
# interrupted push needs to know which commit this release is.
if [[ -n "${GITHUB_OUTPUT-}" ]]; then
  {
    printf 'tag=%s\n' "${tag}"
    printf 'commit-sha=%s\n' "${commit_sha}"
    printf 'source-commit-sha=%s\n' "${source_sha}"
    printf 'committed=%s\n' "${committed}"
    printf 'tag-created=%s\n' "${tag_created}"
  } >> "${GITHUB_OUTPUT}"
fi

if [[ "${push}" == true ]]; then
  if [[ "${committed}" == true ]]; then
    push_target="HEAD"
    if [[ "${GITHUB_REF_TYPE-}" == tag ]]; then
      push_target="HEAD:refs/heads/${DEFAULT_BRANCH-}"
    fi
    echo "Pushing the release commit and tag ${tag}"
    git push --atomic origin "${push_target}" "refs/tags/${tag}"
  elif [[ "${tag_created}" == true ]]; then
    git push --atomic origin "refs/tags/${tag}"
  fi
fi
