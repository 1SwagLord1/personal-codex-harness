"""Daily user job on Apple silicon. Only the standalone CodeGraph link can advance."""
import fcntl
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess as sp
import tarfile
import tempfile
import time
import urllib.request

GRAPH = "colbymchenry/codegraph"
FILE = "codegraph-darwin-arm64.tar.gz"
GH = "/opt/homebrew/bin/gh"
HOME = Path.home()
VERSION = r"(?:0|[1-9]\d*)(?:\.(?:0|[1-9]\d*)){2}"


def run(*args, timeout=180, **kw):
    return sp.run(args, timeout=timeout, check=True, capture_output=True, text=True,
                  stdin=sp.DEVNULL, **kw).stdout.strip()


def api(path):
    return json.loads(run(GH, "api", "--hostname", "github.com", "repos/" + path))


def version(text):
    if not re.fullmatch(VERSION, text):
        raise ValueError("unrecognized version")
    return tuple(map(int, text.split(".")))


def stable(repo, prefix="v"):
    release = api(repo + "/releases/latest")
    tag = release["tag_name"]
    if release["draft"] is not False or release["prerelease"] is not False or not tag.startswith(prefix):
        raise ValueError("not a stable release")
    v = tag[len(prefix):]
    version(v)
    return v, release


def compatible_revision(old, new):
    # Only a narrow patch surface. A release label cannot establish migration safety.
    if version(old)[:2] != version(new)[:2]:
        return False
    diff = api(f"{GRAPH}/compare/v{old}...v{new}")
    files = diff["files"]
    if diff["status"] != "ahead" or not 0 < len(files) < 300:
        return False
    for f in files:
        name = f["filename"]
        if f["status"] == "renamed":
            return False
        if name == "package.json":
            changed = [s.strip() for s in f.get("patch", "").splitlines() if s.startswith(("+", "-"))]
            if changed != [f'-  "version": "{old}",', f'+  "version": "{new}",']:
                return False
        elif not (name.endswith(".md") or name.startswith(("__tests__/", "src/extraction/languages/"))):
            return False
    return diff["commits"][-1]["sha"]


def stage(directory, release, revision):
    tag = release["tag_name"]
    asset, = [a for a in release["assets"] if a["name"] == FILE]
    commit = api(f"{GRAPH}/commits/{tag}")
    if commit["sha"] != revision:
        raise ValueError("release changed after comparison")
    # Release workflow builds before the tag's generated changelog commit.
    if [f["filename"] for f in commit["files"]] != ["CHANGELOG.md"]:
        raise ValueError("unexpected source layout")
    parent, = commit["parents"]
    archive = directory / FILE
    run(GH, "release", "download", tag, "-R", GRAPH, "-p", FILE, "-D", directory, timeout=600)
    with archive.open("rb") as f:
        if asset["digest"] != "sha256:" + hashlib.file_digest(f, "sha256").hexdigest():
            raise ValueError("digest")
    run(GH, "attestation", "verify", archive, "-R", GRAPH, "--signer-workflow",
        GRAPH + "/.github/workflows/release.yml", "--source-digest", parent["sha"])
    root = directory / "codegraph-darwin-arm64"
    with tarfile.open(archive, "r:gz") as tar:
        for member in tar:
            path = Path(member.name)
            if (not (member.isfile() or member.isdir()) or ".." in path.parts
                    or path.parts[:1] != (root.name,)):
                raise ValueError("unsafe archive entry")
            tar.extract(member, directory, filter="data")
    return root


def smoke(exe, expected):
    with tempfile.TemporaryDirectory() as h:
        env = dict(HOME=h, TMPDIR=h, PATH="/usr/bin:/bin", CODEGRAPH_TELEMETRY="0",
                   CODEGRAPH_NO_UPDATE_CHECK="1", DO_NOT_TRACK="1")
        if run(exe, "--version", cwd=h, env=env) != expected:
            raise ValueError("version")
        if "callers" not in run(exe, "--help", cwd=h, env=env):
            raise ValueError("CLI interface")


def busy():
    return any("/codegraph/" in line or "/bin/codegraph " in line
               for line in run("/bin/ps", "-axo", "command=").splitlines())


def graph(home):
    base = home / ".local/opt/codegraph"
    link = home / ".local/bin/codegraph"
    target = link.readlink()
    old = target.parent.parent.name
    if (target != base / old / "bin/codegraph" or target.resolve(strict=True) != target
            or link.parent.resolve(strict=True) != link.parent):
        raise ValueError("unexpected link")
    new, release = stable(GRAPH)
    if version(new) <= version(old):
        return old + (" current" if new == old else " ahead")
    dest = base / new
    revision = compatible_revision(old, new)
    if not revision or dest.exists() or dest.is_symlink() or busy():
        return f"{old} pending {new}"
    with tempfile.TemporaryDirectory(dir=base) as tmp:
        tmp = Path(tmp)
        candidate = stage(tmp, release, revision)
        smoke(candidate / "bin/codegraph", new)
        if busy() or link.readlink() != target or dest.exists() or dest.is_symlink():
            return f"{old} deferred {new}"
        candidate.rename(dest)
        new_target = dest / "bin/codegraph"
        (tmp / "next").symlink_to(new_target)
        (tmp / "prior").symlink_to(target)
        (tmp / "next").replace(link)
        try:
            smoke(link, new)
        except Exception:
            if link.readlink() == new_target:
                (tmp / "prior").replace(link)
            raise
    return f"{old} updated {new}"


def report(current, latest):
    order = version(current), version(latest)
    return current + (" current" if current == latest else
                      " pending " + latest if order[0] < order[1] else " ahead")


def metadata(url):
    with urllib.request.urlopen(url, timeout=30) as r:
        return json.load(r)


def memory_version():
    # Inspect the installed copies without waking a worker or accessing a database.
    root = HOME / ".claude/plugins/marketplaces/thedotmack/plugin"
    v = json.loads((root / "package.json").read_text())["version"]
    version(v)
    roots = [root, HOME / ".claude/plugins/cache/thedotmack/claude-mem" / v,
             HOME / ".codex/plugins/cache/claude-mem-local/claude-mem" / v]
    for name in ("scripts/worker-service.cjs", "scripts/mcp-server.cjs", ".mcp.json"):
        if len({hashlib.sha256((p / name).read_bytes()).digest() for p in roots}) != 1:
            raise ValueError("inconsistent Claude-Mem copies")
    return report(v, stable("thedotmack/claude-mem")[0])


def daily(state, checks):
    state.mkdir(mode=0o700, exist_ok=True)
    with (state / "lock").open("a") as lock:
        try:
            fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except BlockingIOError:
            return 0
        results = {}
        failed = False
        for name, check in checks.items():
            try:
                results[name] = check()
            except Exception as e:
                failed = True
                results[name] = "error " + type(e).__name__
        log = state / "history.jsonl"
        lines = log.read_text().splitlines()[-29:] if log.exists() else []
        lines.append(json.dumps(dict(at=int(time.time()), results=results)))
        temporary = state / "history.new"
        temporary.write_text("\n".join(lines) + "\n")
        temporary.replace(log)
        return int(failed)


if __name__ == "__main__":
    os.umask(0o077)
    os.chdir(HOME)
    os.environ.update(GH_HOST="github.com", GH_PROMPT_DISABLED="1", GH_NO_UPDATE_NOTIFIER="1")
    state = HOME / "Library/Application Support/Personal Codex Harness/Updates"
    raise SystemExit(daily(state, {
        "codegraph": lambda: graph(HOME),
        "codex": lambda: report(run("/opt/homebrew/bin/codex", "--version").split()[-1],
                                stable("openai/codex", "rust-v")[0]),
        "claude-mem": memory_version,
        "bun": lambda: report(run(HOME / ".bun/bin/bun", "--version"), stable("oven-sh/bun", "bun-v")[0]),
        "node": lambda: report(run("/opt/homebrew/bin/node", "--version").removeprefix("v"),
                               metadata("https://formulae.brew.sh/api/formula/node.json")["versions"]["stable"]),
        "npm": lambda: report(run("/opt/homebrew/bin/npm", "--version"),
                              metadata("https://registry.npmjs.org/npm/latest")["version"]),
    }))
