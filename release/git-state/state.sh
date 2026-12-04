#!/usr/bin/env bash
set -euo pipefail

# Report whether the release tag is on the remote at the expected commit, and
# which moving image tags this release may take. The steps after the push read
# this instead of the push result, so a re-run or a cancelled run finishes a
# release that was pushed and never promotes one that was not. This script runs
# after failures too, so it reports "not published" for a release that was not
# created. It fails when the remote cannot be read or its outputs cannot be
# written: a release that may be on the remote must not end in a successful job
# that skipped its promotion.

# Nothing in the checkout may run here: no hook, whatever an earlier step left in .git/hooks.
export GIT_CONFIG_COUNT=1 GIT_CONFIG_KEY_0=core.hooksPath GIT_CONFIG_VALUE_0=/dev/null

tag="${RELEASE_TAG-}"
expected="${RELEASE_COMMIT_SHA-}"
version="${RELEASE_VERSION-}"
remote="${RELEASE_REMOTE:-origin}"
branch="${RELEASE_BRANCH-}"

published=false
tag_latest=true
tag_major=true
tag_minor=true
tag_branch=false

report() {
  if [[ -n "${GITHUB_OUTPUT-}" ]]; then
    {
      printf 'published=%s\n' "${published}"
      printf 'tag-latest=%s\n' "${tag_latest}"
      printf 'tag-major=%s\n' "${tag_major}"
      printf 'tag-minor=%s\n' "${tag_minor}"
      printf 'tag-branch=%s\n' "${tag_branch}"
    } >> "${GITHUB_OUTPUT}"
  fi
  echo "published=${published} tag-latest=${tag_latest} tag-major=${tag_major} tag-minor=${tag_minor} tag-branch=${tag_branch}"
  exit "${1:-0}"
}

# Lists the tags and branches of the remote. The token is read from the environment by a
# credential helper for this command only, so it is not stored in the repository.
list_remote_refs() {
  local arguments=()
  if [[ -n "${RELEASE_TOKEN-}" ]]; then
    # shellcheck disable=SC2016
    arguments=(-c credential.helper= -c 'credential.helper=!f() { echo "username=x-access-token"; echo "password=${RELEASE_TOKEN}"; }; f')
  fi
  git "${arguments[@]}" ls-remote --tags --heads "${remote}"
}

# No tag or commit means the release was not created in this run.
if [[ -z "${tag}" || "${tag}" == *$'\n'* || -z "${expected}" ]]; then
  report
fi
attempt=1
until listing="$(list_remote_refs)"; do
  if (( attempt >= ${RELEASE_STATE_ATTEMPTS:-3} )); then
    echo "::error::Could not list the tags of ${remote}, so it is unknown whether ${tag} was published. Re-run the failed jobs to finish the release." >&2
    report 1
  fi
  attempt=$((attempt + 1))
  sleep "${RELEASE_STATE_RETRY_SECONDS:-5}"
done

# newer A B C X Y Z: true when version A.B.C is higher than X.Y.Z.
newer() {
  if (( 10#$1 != 10#$4 )); then (( 10#$1 > 10#$4 )); return; fi
  if (( 10#$2 != 10#$5 )); then (( 10#$2 > 10#$5 )); return; fi
  (( 10#$3 > 10#$6 ))
}

# The tag is the release-tag prefix followed by the version.
own=()
prefix=''
if [[ -n "${version}" && "${tag}" == *"${version}" && "${version}" =~ ^([0-9]+)\.([0-9]+)\.([0-9]+) ]]; then
  own=("${BASH_REMATCH[1]}" "${BASH_REMATCH[2]}" "${BASH_REMATCH[3]}")
  prefix="${tag%"${version}"}"
fi

direct=''
peeled=''
head=''
while IFS=$'\t' read -r sha ref; do
  case "${ref}" in
    "refs/tags/${tag}") direct="${sha}" ;;
    "refs/tags/${tag}^{}") peeled="${sha}" ;;
    refs/heads/*)
      if [[ -n "${branch}" && "${ref}" == "refs/heads/${branch}" ]]; then
        head="${sha}"
      fi
      continue
      ;;
  esac
  name="${ref#refs/tags/}"
  # Only final releases with this prefix count; an annotated tag's ^{} line repeats its name.
  if [[ "${#own[@]}" -eq 3 && "${name}" == "${prefix}"* && "${name#"${prefix}"}" =~ ^([0-9]+)\.([0-9]+)\.([0-9]+)$ ]]; then
    other=("${BASH_REMATCH[1]}" "${BASH_REMATCH[2]}" "${BASH_REMATCH[3]}")
    if newer "${other[@]}" "${own[@]}"; then
      # A newer release already took the moving tags; an older one must not take them back.
      tag_latest=false
      if (( 10#${other[0]} == 10#${own[0]} )); then
        tag_major=false
        if (( 10#${other[1]} == 10#${own[1]} )); then
          tag_minor=false
        fi
      fi
    fi
  fi
done <<< "${listing}"

# An annotated tag lists its commit on the ^{} line.
if [[ "${peeled:-${direct}}" == "${expected}" ]]; then
  published=true
  # The branch image tags follow the newest release of their branch: this release, when it is the newest
  # release or the branch still points to it. A maintenance branch's newest release is not the newest version.
  if [[ "${tag_latest}" == true || "${head}" == "${expected}" ]]; then
    tag_branch=true
  fi
fi
report
