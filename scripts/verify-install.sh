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
# Reject ambiguous keys before a decoder can silently choose their last value.
verify_json() {
  python3 -I -B - "$@" <<'PY'
import json
import re
import sys


def unique_object(pairs):
    result = dict(pairs)
    if len(result) != len(pairs):
        raise ValueError("duplicate key")
    return result


def reject_constant(value):
    raise ValueError("invalid JSON constant")


def installation(records, repo, plugin):
    if not isinstance(records, list):
        raise ValueError("expected an installed array")
    for record in records:
        if not isinstance(record["pluginId"], str) or not record["pluginId"]:
            raise ValueError("missing plugin identity")

    # Count identities before filtering out disabled or incomplete records.
    matches = [r for r in records if r["pluginId"] == "personal-engineering@personal-harness"]
    if len(matches) != 1:
        raise ValueError("expected exactly one installation")
    record = matches[0]
    if record["installed"] is not True or record["enabled"] is not True:
        raise ValueError("installed and enabled must both be true")
    origin = record["marketplaceSource"]
    if origin["sourceType"] != "git" or origin["source"] != repo:
        raise ValueError("unexpected marketplace source")
    version = record["version"]
    if not re.fullmatch(r"[0-9]+\.[0-9]+\.[0-9]+", version):
        raise ValueError("invalid version")
    path = record["source"]["path"]
    if not (isinstance(path, str) and path.startswith("/") and path.endswith("/" + plugin)
            and not re.search(r"[\r\n\x00]", path)):
        raise ValueError("invalid source path")
    return version, path


mode, filename, expected = sys.argv[1:4]
try:
    with open(filename, encoding="utf-8") as file:
        data = json.load(file, object_pairs_hook=unique_object, parse_constant=reject_constant)
    if mode == "list":
        version, path = installation(data["installed"], expected, sys.argv[4])
        print(version, path, sep="\n")
    elif data["name"] != "personal-engineering" or data["version"] != expected:
        raise ValueError("unexpected plugin name or version")
except (KeyError, TypeError, ValueError, RecursionError) as error:
    sys.exit(f"Invalid personal-engineering@personal-harness evidence in {filename}: {error}")
PY
}
verify_json list list.json "$repo" "$plugin" > record
{
  IFS= read -r version
  IFS= read -r source_dir
} < record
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
verify_json manifest "$cache/plugin.json" "$version"
echo "personal-engineering@personal-harness $version matches main $main"
