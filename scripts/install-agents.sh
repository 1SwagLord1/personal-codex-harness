#!/usr/bin/env bash
# Install reviewed role definitions from the accepted GitHub main commit.
set -euo pipefail
umask 077

fail() { echo "$*" >&2; exit 1; }
[[ $# == 1 && $1 =~ ^[0-9a-f]{40}$ ]] || fail "Usage: bash scripts/install-agents.sh ACCEPTED_MAIN_SHA"
home=${CODEX_HOME:-"$HOME/.codex"}
target_dir="$home/agents"
[[ -d "$home" ]] || fail "Missing Codex home: $home"
[[ ! -L "$target_dir" && ( ! -e "$target_dir" || -d "$target_dir" ) ]] || fail "Unsafe target directory: $target_dir"

repo=repos/1SwagLord1/personal-codex-harness
main=$(gh api --hostname github.com "$repo/commits/main" --jq .sha)
[[ "$main" == "$1" ]] || fail "GitHub main does not match the supplied SHA"
stage=$(mktemp -d "$home/.agents.XXXXXXXX")
trap 'rm -rf "$stage"' EXIT
for name in pe-explorer pe-architect pe-implementer pe-diagnostician pe-reviewer pe-verifier; do
  gh api --hostname github.com -H 'Accept: application/vnd.github.raw+json' \
    "$repo/contents/agents/$name.toml?ref=$main" > "$stage/$name.toml"
done
python3 -I "$(dirname "$0")/validate-agents.py" "$stage"

# Validate every destination and back up every replacement before the first move.
backup=
for source in "$stage"/*.toml; do
  name=${source##*/}
  target="$target_dir/$name"
  [[ ! -L "$target" && ( ! -e "$target" || -f "$target" ) ]] || fail "Unsafe target: $target"
  if [[ -f "$target" ]]; then
    if cmp -s "$source" "$target"; then
      rm "$source"
      continue
    fi
    if [[ -z "$backup" ]]; then
      [[ ! -L "$home/backups" ]] || fail "Unsafe backup directory"
      mkdir -p "$home/backups"
      backup=$(mktemp -d "$home/backups/agents.XXXXXXXX")
      echo "Saving previous definitions to $backup"
    fi
    cp -p "$target" "$backup/$name"
    cmp "$target" "$backup/$name"
  fi
done

shopt -s nullglob
set -- "$stage"/*.toml
if [[ $# == 0 ]]; then
  echo "Already installed at $target_dir ($main)"
  exit 0
fi
if [[ ! -d "$target_dir" ]]; then mkdir "$target_dir"; fi
[[ ! -L "$target_dir" ]] || fail "Unsafe target directory: $target_dir"
mv "$@" "$target_dir/" || {
  status=$?
  # A failed batch move can still publish any subset of its operands.
  published=
  for source in "$@"; do
    name=${source##*/}
    target="$target_dir/$name"
    if [[ ! -e "$source" && -f "$target" && ! -L "$target" ]]; then
      published="${published:+$published }$name"
    fi
  done
  {
    echo "Role publication failed at $target_dir."
    echo "Published roles: ${published:-none}"
    echo "Backup: ${backup:-none}"
    echo "Resolve the move error and rerun the installer with $main if still accepted main."
  } >&2
  exit "$status"
}
echo "Installed $main at $target_dir. Start a new Codex session."
