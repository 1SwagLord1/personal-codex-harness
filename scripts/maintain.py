"""Daily user job on Apple silicon. Only the standalone CodeGraph link can advance."""
import base64
import fcntl
import hashlib
import http.client
import json
import os
from pathlib import Path
import re
import subprocess as sp
import sys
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


# Accepted source, GitHub asset and extracted files from the verified first install.
INITIAL = {
    "version": "1.6.7",
    "source": "a9ca3998927a91e840c63cc3defa9f83b091032b",
    "archive": "76ed0835ec605ee7c3542325c33af358e53f75db9280eae1eea6636f62f7542e",
    "bundle": "62b6b13ee0f1d7d5a16c0ee3654f67d6989dc6dc1e2ef5ae7491afbad7b9f656",
    "installed": True,
}


def bundle_digest(root):
    digest = hashlib.sha256()
    for path in sorted(root.rglob("*")):
        if path.is_symlink() or not (path.is_dir() or path.is_file()):
            raise ValueError("unexpected CodeGraph entry")
        if path.is_file():
            digest.update(os.fsencode(path.relative_to(root)) + b"\0")
            digest.update(bytes([bool(path.stat().st_mode & 0o111)]))
            with path.open("rb") as f:
                digest.update(hashlib.file_digest(f, "sha256").digest())
    return digest.hexdigest()


def baseline(root):
    # Only the verified first installation has an embedded receipt.
    receipt = INITIAL if root.name == INITIAL["version"] else json.loads(
        (root.parent / (root.name + ".installed.json")).read_text())
    if (receipt["version"] != root.name or receipt["installed"] is not True
            or not re.fullmatch("[a-f0-9]{40}", receipt["source"])
            or not re.fullmatch("[a-f0-9]{64}", receipt["archive"])
            or receipt["bundle"] != bundle_digest(root)):
        raise ValueError("unverified installation")
    return receipt["source"]


def compatible_revision(old, source, new):
    # Only a narrow patch surface. A release label cannot establish migration safety.
    if version(old)[:2] != version(new)[:2]:
        return False
    diff = api(f"{GRAPH}/compare/{source}...v{new}")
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
    return root, parent["sha"], asset["digest"].removeprefix("sha256:")


# Fail closed on hosts without this macOS sandbox or its dynamic loader rules.
SANDBOX = "/usr/bin/sandbox-exec"
PROFILE = """
(version 1)
(deny default)
(import "dyld-support.sb")
(allow file-read-metadata (path-ancestors (param "BUNDLE") (param "SCRATCH"))
    (literal "/") (literal "/dev") (literal "/usr") (literal "/bin") (literal "/usr/bin"))
(allow process-fork)
(allow process-exec (literal "/bin/sh") (literal "/bin/bash") (literal "/usr/bin/dirname")
    (literal "/usr/bin/readlink") (subpath (param "BUNDLE")))
(allow file-read* (subpath (param "BUNDLE")) (subpath (param "SCRATCH"))
    (subpath "/System/Library") (subpath "/usr/lib") (subpath "/usr/share/icu")
    (literal "/bin/sh") (literal "/bin/bash") (literal "/usr/bin/dirname")
    (literal "/usr/bin/readlink") (literal "/private/var/select/sh")
    (literal "/dev/null") (literal "/dev/urandom") (literal "/dev/random"))
(allow file-write* (subpath (param "SCRATCH")) (literal "/dev/null"))
(allow sysctl-read)
"""


def isolated(root, *args):
    with tempfile.TemporaryDirectory() as h:
        h = str(Path(h).resolve())
        env = dict(HOME=h, TMPDIR=h, PATH="/usr/bin:/bin", CODEGRAPH_TELEMETRY="0",
                   CODEGRAPH_NO_UPDATE_CHECK="1", DO_NOT_TRACK="1")
        return run(SANDBOX, "-D", f"BUNDLE={root}", "-D", f"SCRATCH={h}", "-p", PROFILE,
                   *args, cwd=h, env=env, timeout=30, start_new_session=True)


def smoke(root, expected):
    exe = root / "bin/codegraph"
    if isolated(root, exe, "--version") != expected:
        raise ValueError("version")
    if "callers" not in isolated(root, exe, "--help"):
        raise ValueError("CLI interface")


def busy():
    # Advisory only. Never edit a running bundle, signal a process or open an index.
    commands = run("/bin/ps", "-axww", "-o", "command=")
    return not commands or bool(re.search(r"(?:^|[\s/])codegraph(?:[\s/]|$)", commands, re.M))


def graph(home):
    base = home / ".local/opt/codegraph"
    link = home / ".local/bin/codegraph"
    target = link.readlink()
    old = target.parent.parent.name
    if (target != base / old / "bin/codegraph" or target.resolve(strict=True) != target
            or link.parent.resolve(strict=True) != link.parent):
        raise ValueError("unexpected link")
    source = baseline(base / old)
    new, release = stable(GRAPH)
    if version(new) <= version(old):
        return report(old, new)
    dest = base / new
    receipt = base / (new + ".installed.json")
    if dest.exists() or dest.is_symlink() or receipt.exists() or receipt.is_symlink():
        return f"{old} reconcile {new}"
    revision = compatible_revision(old, source, new)
    if not revision or busy():
        return f"{old} pending {new}"
    with tempfile.TemporaryDirectory(dir=base) as tmp:
        tmp = Path(tmp)
        candidate, build, archive = stage(tmp, release, revision)
        digest = bundle_digest(candidate)
        if busy():
            return f"{old} deferred {new}"
        smoke(candidate, new)
        new_target = dest / "bin/codegraph"
        (tmp / "next").symlink_to(new_target)
        (tmp / "prior").symlink_to(target)
        # A late deferral must leave the version slot available for the next run.
        if (baseline(base / old) != source or busy() or link.readlink() != target
                or dest.exists() or dest.is_symlink() or receipt.exists() or receipt.is_symlink()):
            return f"{old} deferred {new}"
        candidate.rename(dest)
        (tmp / "next").replace(link)
        try:
            if link.resolve(strict=True) != new_target:
                raise ValueError("unexpected switch")
            smoke(dest, new)
            if link.readlink() != new_target or bundle_digest(dest) != digest:
                raise ValueError("installation changed")
            with receipt.open("x") as f:
                json.dump(dict(version=new, source=build, archive=archive, bundle=digest,
                               installed=True, at=int(time.time())), f)
        except Exception:
            if link.readlink() == new_target:
                (tmp / "prior").replace(link)
            raise
    return f"{old} updated {new}"


def report(current, latest):
    order = version(current), version(latest)
    return current + (" current" if current == latest else
                      " pending " + latest if order[0] < order[1] else " ahead")


# Accepted standalone Darwin arm64 executables. Check installed bytes without running them.
SECURITY_CLI = {
    "gitleaks": ("gitleaks/gitleaks", "8.30.1",
                 "ba52fb1bfabbcde42f032afad3d6e0b19dff8ed105229a16e7caa338bbc0e84f"),
    "osv-scanner": ("google/osv-scanner", "2.8.0",
                    "43dae2cfd45e3ccddeef50218a098a89b35e6f72aad500b94095cea58fad3ee8"),
}


def security_cli(home, name):
    repo, current, expected = SECURITY_CLI[name]
    link = home / ".local/bin" / name
    target = home / ".local/opt" / name / current / "bin" / name
    if not link.is_symlink() and not link.exists():
        return "inactive"
    if (not link.is_symlink() or link.readlink() != target or target.is_symlink()
            or not target.is_file() or not os.access(target, os.X_OK)
            or hashlib.sha256(target.read_bytes()).hexdigest() != expected):
        return "unknown installation, check required"
    return report(current, stable(repo)[0])


def metadata(url):
    with urllib.request.urlopen(url, timeout=30) as r:
        return json.load(r)


def running_version():
    # A direct loopback GET only. Never follow redirects, spawn a worker or use a proxy.
    conn = http.client.HTTPConnection("127.0.0.1", 37701, timeout=3)
    try:
        conn.request("GET", "/api/health")
        response = conn.getresponse()
        if response.status != 200:
            return "unknown"
        health = json.loads(response.read(65536))
        pid, v = health["pid"], health["version"]
        version(v)
        if type(pid) is not int or pid <= 1:
            return "unknown"
        owner = run("/usr/sbin/lsof", "-nP", "-t", "-a", "-p", str(pid),
                    "-iTCP:37701", "-sTCP:LISTEN", timeout=5)
        if owner != str(pid):
            return "unknown"
        ready = health.get("initialized") and health.get("mcpReady")
        return v if ready else v + " not ready"
    except (OSError, http.client.HTTPException, sp.SubprocessError, KeyError, TypeError, ValueError):
        return "unknown"
    finally:
        conn.close()


def memory_version():
    root = HOME / ".claude/plugins/marketplaces/thedotmack/plugin"
    v = json.loads((root / "package.json").read_text())["version"]
    version(v)
    roots = [root, HOME / ".claude/plugins/cache/thedotmack/claude-mem" / v,
             HOME / ".codex/plugins/cache/claude-mem-local/claude-mem" / v]
    inventory = json.loads((root.parent / ".claude-plugin/marketplace.json").read_text())
    advertised, = [p["version"] for p in inventory["plugins"] if p["name"] == "claude-mem"]
    labels = [f"marketplace={v}" if advertised == v else "marketplace=mismatch"]
    for name, folder in zip(("Claude", "Codex"), roots[1:]):
        ok = all((folder / f).is_file() and (folder / f).read_bytes() == (root / f).read_bytes()
                 for f in ("package.json", ".codex-plugin/plugin.json", ".claude-plugin/plugin.json",
                           "scripts/worker-service.cjs"))
        labels.append(f"{name}={v if ok else 'mismatch'}")
    mcp = all((folder / f).is_file() and (folder / f).read_bytes() == (root / f).read_bytes()
              for folder in roots[1:] for f in ("scripts/mcp-server.cjs", ".mcp.json"))
    labels.append(f"MCP-bundle={v if mcp else 'mismatch'}")
    protocol = (root.parent / "src/launcher/launcher-protocol.ts").read_text()
    expected = re.search(r"LAUNCHER_PROTOCOL = (\d+);", protocol)[1]
    try:
        actual = run(HOME / ".local/bin/claude-mem", "--version", timeout=5)
    except (OSError, sp.SubprocessError):
        actual = "unknown"
    labels.append("launcher-protocol=" + (actual if actual.isdecimal() else "unknown"))
    if actual != expected:
        labels.append("expected=" + expected)
    worker = running_version()
    labels.append("worker=" + worker)
    if worker != v or actual != expected or any("mismatch" in s for s in labels):
        labels.append("check required")
    return "release=" + report(v, stable("thedotmack/claude-mem")[0]) + " " + " ".join(labels)


def nmt(home):
    """Detect changes to an explicitly activated public canon. Never fetch an installer."""
    root = home / ".local/share/personal-harness/nmt"
    active = root / "current"
    if not active.is_symlink() and not active.exists():
        return "inactive"
    target = active.resolve(strict=True)
    if target.parent != (root / "releases").resolve() or not re.fullmatch("[a-f0-9]{40}", target.name):
        raise ValueError("unexpected NMT release")
    receipt = json.loads((target / "receipt.json").read_text())
    current = receipt["version"]
    version(current)
    if receipt["commit"] != target.name:
        raise ValueError("unexpected NMT receipt")
    repo = "zamesin/Next-Move-Theory-Canon-and-Skills"
    head = api(repo + "/commits/main")
    sha = head["sha"]
    if not re.fullmatch("[a-f0-9]{40}", sha):
        raise ValueError("invalid upstream revision")
    if sha == target.name:
        if head["commit"]["tree"]["sha"] != receipt["tree"]:
            raise ValueError("unexpected NMT tree")
        return f"{current} current {sha[:12]}"
    change = api(f"{repo}/contents/CHANGELOG.md?ref={sha}")
    if change["encoding"] != "base64":
        raise ValueError("unknown changelog encoding")
    body = base64.b64decode("".join(change["content"].split()), validate=True).decode()
    heading = re.search(r"^##[ \t]+(?!Versioning\s*$)(\S+)", body, re.M)
    if not heading:
        raise ValueError("missing NMT version")
    latest = heading[1]
    version(latest)
    return f"{current} pending review {latest} {sha[:12]}"


def status(state):
    def reject_constant(value):
        raise ValueError

    try:
        # Only LF separates JSONL records. JSON accepts the CR in CRLF as whitespace.
        data = (state / "history.jsonl").read_bytes()
        if not data:
            raise FileNotFoundError
        last = data.removesuffix(b"\n").rpartition(b"\n")[2]
        latest = json.loads(last.decode("utf-8"), parse_constant=reject_constant)
        if not isinstance(latest, dict) or type(latest.get("at")) is not int:
            raise ValueError
        results = latest.get("results")
        if not isinstance(results, dict) or not results:
            raise ValueError
        lines = [time.strftime("%Y-%m-%d %H:%M:%S %Z", time.localtime(latest["at"]))]
        for name, value in results.items():
            if not name.strip() or not isinstance(value, str) or not value.strip():
                raise ValueError
            line = f"{name} {value}"
            if not line.isprintable():
                raise ValueError
            lines.append(line)
        output = "\n".join(lines)
        output.encode(sys.stdout.encoding or "utf-8")
    except FileNotFoundError:
        raise SystemExit("Maintenance status unavailable. No history yet. Wait for the first daily check.") from None
    except (OSError, ValueError, OverflowError, RecursionError):
        raise SystemExit("Maintenance status unavailable. Check history.jsonl and its last record.") from None

    print(output)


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
        # Match status's LF boundaries without decoding earlier, possibly damaged records.
        data = log.read_bytes() if log.exists() else b""
        lines = data.removesuffix(b"\n").rsplit(b"\n", 29)[-29:] if data else []
        lines.append(json.dumps(dict(at=int(time.time()), results=results)).encode("utf-8"))
        temporary = state / "history.new"
        temporary.write_bytes(b"\n".join(lines) + b"\n")
        temporary.replace(log)
        return int(failed)


if __name__ == "__main__":
    os.umask(0o077)
    os.chdir(HOME)
    os.environ.update(GH_HOST="github.com", GH_PROMPT_DISABLED="1", GH_NO_UPDATE_NOTIFIER="1")
    state = HOME / "Library/Application Support/Personal Codex Harness/Updates"
    if sys.argv[1:] == ["--status"]:
        status(state)
        raise SystemExit(0)
    if sys.argv[1:]:
        raise SystemExit("usage: maintain.py [--status]")
    raise SystemExit(daily(state, {
        "codegraph": lambda: graph(HOME),
        "codex": lambda: report(run("/opt/homebrew/bin/codex", "--version").split()[-1],
                                stable("openai/codex", "rust-v")[0]),
        "claude-mem": memory_version,
        "nmt": lambda: nmt(HOME),
        "gitleaks": lambda: security_cli(HOME, "gitleaks"),
        "osv-scanner": lambda: security_cli(HOME, "osv-scanner"),
        "bun": lambda: report(run(HOME / ".bun/bin/bun", "--version"), stable("oven-sh/bun", "bun-v")[0]),
        "node": lambda: report(run("/opt/homebrew/bin/node", "--version").removeprefix("v"),
                               metadata("https://formulae.brew.sh/api/formula/node.json")["versions"]["stable"]),
        "npm": lambda: report(run("/opt/homebrew/bin/npm", "--version"),
                              metadata("https://registry.npmjs.org/npm/latest")["version"]),
    }))
