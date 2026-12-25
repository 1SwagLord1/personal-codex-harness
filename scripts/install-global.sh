#!/usr/bin/env bash
# Run manually after review, with the accepted GitHub main commit.
set -euo pipefail
umask 077

fail() { echo "$*" >&2; exit 1; }
[[ $# == 1 && $1 =~ ^[0-9a-f]{40}$ ]] || fail "Usage: bash scripts/install-global.sh ACCEPTED_MAIN_SHA"
home=${CODEX_HOME:-"$HOME/.codex"}
target="$home/AGENTS.md"
override="$home/AGENTS.override.md"
[[ -d "$home" ]] || fail "Missing Codex home: $home"
check_destination() {
  [[ ! -e "$override" && ! -L "$override" ]] || fail "Resolve the global override first: $override"
  [[ ! -L "$target" && ( ! -e "$target" || -f "$target" ) ]] || fail "Unsafe target: $target"
}
check_destination

repo=repos/1SwagLord1/personal-codex-harness
main=$(gh api --hostname github.com "$repo/commits/main" --jq .sha)
[[ "$main" == "$1" ]] || fail "GitHub main does not match the supplied SHA"

stage=$(mktemp "$home/.AGENTS.XXXXXXXX")
trap 'rm -f "$stage"' EXIT
gh api --hostname github.com -H 'Accept: application/vnd.github.raw+json' \
  "$repo/contents/instructions/global/AGENTS.md?ref=$main" > "$stage"
grep -qx '# Engineering decisions and delivery' "$stage" || fail "Unexpected global policy"

check_destination
if [[ -f "$target" ]]; then
  if cmp -s "$target" "$stage"; then
    echo "Already installed at $target ($main)"
    exit 0
  fi
  [[ ! -L "$home/backups" ]] || fail "Unsafe backups directory: $home/backups"
  mkdir -p "$home/backups"
  backup=$(mktemp -d "$home/backups/global-policy.XXXXXXXX")
  cp -p "$target" "$backup/AGENTS.md"
  cmp "$target" "$backup/AGENTS.md"
  echo "Previous policy saved to $backup/AGENTS.md"
fi

mv "$stage" "$target"
echo "Installed $main at $target. Start a new Codex session."
