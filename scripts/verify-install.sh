#!/usr/bin/env bash
set -euo pipefail

repo=https://github.com/1SwagLord1/personal-codex-harness.git
plugin=plugins/personal-engineering
home=${CODEX_HOME:-"$HOME/.codex"}
tmp_base=${TMPDIR:-/tmp}
[[ "$tmp_base" = /* ]] || tmp_base="$PWD/$tmp_base"
tmp=$(mktemp -d "${tmp_base%/}/verify-install.XXXXXXXX")
trap 'rm -rf "$tmp"' EXIT

# Resolve the configured Git marketplace outside any development checkout.
cd "$tmp"
codex plugin list --marketplace personal-harness --json > list.json
version=$(jq -er --arg repo "$repo" '
  .installed[] | select(.pluginId == "personal-engineering@personal-harness"
    and .installed and .enabled and .marketplaceSource.sourceType == "git"
    and .marketplaceSource.source == $repo)
  | .version | select(test("^[0-9]+\\.[0-9]+\\.[0-9]+$"))
' list.json) || { echo "Expected an enabled plugin from $repo" >&2; exit 1; }
source_dir=$(jq -er '.installed[] | select(.pluginId == "personal-engineering@personal-harness") | .source.path' list.json)
root=${source_dir%/"$plugin"}
cache="$home/plugins/cache/personal-harness/personal-engineering/$version"
main=$(git ls-remote --exit-code "$repo" refs/heads/main | cut -f1)
actual=$(git -C "$root" rev-parse HEAD)
if [[ "$actual" != "$main" ]]; then
  echo "Marketplace at $actual, expected main $main" >&2
  exit 1
fi

git -C "$root" archive "$main" "$plugin" .agents/plugins/marketplace.json | tar -xf -
git diff --no-index --stat -- .agents/plugins/marketplace.json "$root/.agents/plugins/marketplace.json"
git diff --no-index --stat -- "$plugin" "$source_dir"
git diff --no-index --stat -- "$plugin" "$cache"
jq -e --arg version "$version" '.name == "personal-engineering" and .version == $version' "$cache/plugin.json" >/dev/null
echo "personal-engineering@personal-harness $version matches main $main"
