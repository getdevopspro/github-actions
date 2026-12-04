#!/usr/bin/env bash
set -euo pipefail

# Push a release that another job prepared. The release commit arrives in a Git
# bundle, which any job of the run can write, so it is pushed only when its SHA
# is the one the preparing job reported, its only parent is the commit checked
# out here, and it changes only the files the caller allows. Branch and tag
# move together or not at all.

fail() {
  echo "::error::$*" >&2
  exit 1
}

# Nothing in the checkout may run while the release is pushed: no hook, whatever an earlier step left in .git/hooks.
export GIT_CONFIG_COUNT=1 GIT_CONFIG_KEY_0=core.hooksPath GIT_CONFIG_VALUE_0=/dev/null

tag="${RELEASE_TAG-}"
commit_sha="${RELEASE_COMMIT_SHA-}"
source_sha="${RELEASE_SOURCE_SHA-}"
expected_source_sha="${RELEASE_EXPECTED_SOURCE_SHA-}"
bundle="${RELEASE_BUNDLE_PATH-}"
branch="${RELEASE_TARGET_BRANCH-}"
remote="${RELEASE_REMOTE:-origin}"

sha_pattern='^([0-9a-f]{40}|[0-9a-f]{64})$'
if [[ ! "${commit_sha}" =~ ${sha_pattern} || ! "${source_sha}" =~ ${sha_pattern} ]]; then
  fail 'commit-sha and source-commit-sha must be full lowercase commit SHAs'
fi
if [[ -z "${tag}" || "${tag}" == *$'\n'* ]] || ! git check-ref-format "refs/tags/${tag}"; then
  fail "The release tag is not a valid tag name: ${tag}"
fi
if [[ "${source_sha}" != "${expected_source_sha}" ]]; then
  fail "The release was prepared from commit ${source_sha}, but this job checked out ${expected_source_sha}. Nothing was pushed."
fi

# Runs a Git command that contacts the remote. The token is read from the
# environment by a credential helper for this command only, so it is never
# stored in the repository configuration, where later steps could read it.
remote_git() {
  local arguments=()
  if [[ -n "${RELEASE_TOKEN-}" ]]; then
    # shellcheck disable=SC2016
    arguments=(-c credential.helper= -c 'credential.helper=!f() { echo "username=x-access-token"; echo "password=${RELEASE_TOKEN}"; }; f')
  fi
  git "${arguments[@]}" "$@"
}

# Prints the commit the tag points to on the remote, or nothing when the tag is missing.
# Fails when the remote cannot be read: an unknown state must not look like a missing tag.
remote_tag_commit() {
  local listing
  # An annotated tag lists its commit on a second line that ends in ^{}.
  listing="$(remote_git ls-remote --tags "${remote}" "refs/tags/${tag}" "refs/tags/${tag}^{}")" || return 1
  awk -v ref="refs/tags/${tag}" '
    $2 == ref "^{}" { peeled = $1 }
    $2 == ref { direct = $1 }
    END { if (peeled != "") print peeled; else if (direct != "") print direct }
  ' <<< "${listing}"
}

explain_rejection() {
  local tag_commit branch_head
  tag_commit="$(remote_tag_commit || true)"
  branch_head="$(remote_git ls-remote --heads "${remote}" "refs/heads/${branch}" | awk -v ref="refs/heads/${branch}" '$2 == ref { print $1 }' || true)"
  if [[ -n "${tag_commit}" ]]; then
    echo "::error::Tag ${tag} appeared on ${remote} at ${tag_commit} while this release was being built. Nothing was pushed and no image was promoted." >&2
  elif [[ "${branch_head}" != "${source_sha}" ]]; then
    echo "::error::Branch ${branch} moved from ${source_sha} to ${branch_head:-a deleted branch} while this release was being built, so the release cannot be pushed. Nothing was pushed and no image was promoted. The run of the newer commit releases these changes; if that commit started no run, start the release workflow by hand on ${branch}." >&2
  else
    echo "::error::The push of ${tag} was rejected. Nothing was pushed and no image was promoted." >&2
  fi
}

# Checks the release commit, which must be in the local repository: its only parent is the commit
# checked out here, and it changes only the files the calling workflow allows. The preparing job
# may run where earlier jobs left state behind, so what it reports is checked, not trusted.
check_release_commit() {
  local parents unexpected path
  local allowed=() excluded=()
  # Read the parents from the commit itself: a shallow checkout hides them from rev-list.
  parents="$(git cat-file commit "${commit_sha}" | awk '/^$/ { exit } $1 == "parent" { print $2 }')"
  if [[ "${parents}" != "${source_sha}" ]]; then
    fail "The release commit ${commit_sha} must have ${source_sha} as its only parent. Nothing was pushed."
  fi
  read -r -a allowed <<< "${RELEASE_ALLOWED_FILES-}"
  for path in "${allowed[@]}"; do
    excluded+=(":(exclude)${path}")
  done
  # No rename detection and no submodule settings: every changed path must be listed.
  unexpected="$(git diff --no-renames --ignore-submodules=none --name-only "${source_sha}" "${commit_sha}" -- . "${excluded[@]}")"
  if [[ -n "${unexpected}" ]]; then
    echo '::error::The release commit changes files that the calling workflow does not list in git-add-files. Nothing was pushed:' >&2
    printf '%s\n' "${unexpected}" >&2
    exit 1
  fi
}

if [[ -z "${branch}" ]] || ! git check-ref-format "refs/heads/${branch}"; then
  fail "The target branch is not a valid branch name: ${branch}"
fi

prepared_ref="refs/release-prepared/${tag}"
current="$(remote_tag_commit)" || fail "Could not read tag ${tag} from ${remote}. Nothing was pushed."
if [[ "${current}" == "${commit_sha}" ]]; then
  # A re-run after the push: finish the same release instead of making another one. The tag must
  # still be this run's release, not an earlier release that the preparing job reported again.
  if [[ "${commit_sha}" != "${source_sha}" ]]; then
    remote_git fetch --quiet --no-tags --depth 2 "${remote}" "+refs/tags/${tag}:${prepared_ref}"
    check_release_commit
  fi
  echo "Tag ${tag} is already on ${remote} at ${commit_sha}; nothing to push"
  exit 0
fi
if [[ -n "${current}" ]]; then
  fail "Tag ${tag} already exists on ${remote} at ${current}, not at the prepared commit ${commit_sha}. Nothing was pushed."
fi

if [[ "${commit_sha}" == "${source_sha}" ]]; then
  # Nothing was committed for this release, so only the tag is new. The branch is pushed to the
  # commit it must already be at, which changes nothing and refuses the release when it moved.
  branch_target="${source_sha}"
else
  if [[ ! -f "${bundle}" ]]; then
    fail "The release bundle is missing: ${bundle}. Nothing was pushed."
  fi
  if ! verification="$(git bundle verify --quiet "${bundle}" 2>&1)"; then
    printf '%s\n' "${verification}" >&2
    fail 'The release bundle does not apply to this checkout. Nothing was pushed.'
  fi
  git fetch --quiet --no-tags "${bundle}" "+refs/tags/${tag}:${prepared_ref}"
  fetched="$(git rev-parse --verify "${prepared_ref}^{commit}")"
  if [[ "${fetched}" != "${commit_sha}" ]]; then
    fail "The release bundle holds commit ${fetched}, but the preparing job reported ${commit_sha}. Nothing was pushed."
  fi
  check_release_commit
  branch_target="${commit_sha}"
fi

echo "Pushing ${tag} at ${commit_sha}"
# The lease states the rule exactly: the branch must still be at the commit the release was built from.
if ! remote_git push --atomic "--force-with-lease=refs/heads/${branch}:${source_sha}" "${remote}" \
  "${branch_target}:refs/heads/${branch}" "${commit_sha}:refs/tags/${tag}"; then
  explain_rejection
  exit 1
fi
