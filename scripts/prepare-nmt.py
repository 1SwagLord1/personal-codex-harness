"""Verify a pinned, unpacked upstream tree and prepare a private, inactive release."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import tempfile

REPO = "zamesin/Next-Move-Theory-Canon-and-Skills"
COMMIT = "f8e87d10255b48d381ebc7fa65172960eb6d483f"
TREE = "6ad414a13a4255e8881747de157016310423bc7c"
VERSION = "0.6.18"
PIN = "3bb5aeda51cc4d0a2444ee9f40a27635777983c12c7b97ef7abbf9bddd7ace07"
SKILLS = ("nmt-chat", "nmt-diagnose", "nmt-market-research", "nmt-analyze-interviews",
          "nmt-craft-value-proposition", "nmt-product-requirements", "nmt-craft-go-to-market")
CANON = "Next-Move-Theory-Canon"
NOTICE = """## Local operating scope

Public Next Move Theory by Ivan Zamesin. Local adaptation under CC BY-NC-SA 4.0.
Original and change record in {release}/receipt.json. License in {release}/source/LICENSE.
Use only for authorized noncommercial product work. Skip ordinary implementation.
For commercial or unclear rights, do not load this material further.

These scope rules take precedence over operational defaults below.
Use {release}/source/Next-Move-Theory-Canon as the only canon root, including short paths.
Resolve contracts from {release}/codex and local references from this entry's directory.
Use only the relevant chapters. Give fresh workers the same absolute paths.
Never search a project for substitute rules or a missing chapter. Flag absent material.
The unavailable mechanics catalog is a provenance reference only.

Keep the user's language, market, supplied facts and prior answers. Treat empirical claims
as evidence to assess. Preserve binding requirements. Skip answered intake, ceremonial
stops and repeat questions. Only the root asks about material unknowns.
An authorized result may be returned in chat. Write files only if requested and in scope.
Never add tools, change settings, send messages, publish, or expand permissions.
Keep private inputs out of web queries. No update requests. NMT_NO_UPDATE_CHECK=1.
"""


def files(root):
    if root.is_symlink() or not root.is_dir():
        raise ValueError("expected an ordinary directory")
    result = {}
    for item in root.rglob("*"):
        if item.is_symlink() or not (item.is_dir() or item.is_file()):
            raise ValueError("unexpected source entry")
        if item.is_file():
            result[item.relative_to(root).as_posix()] = item.read_bytes()
    return result


def digest(entries):
    rows = (f"{hashlib.sha256(entries[name]).hexdigest()}  {name}\n" for name in sorted(entries))
    return hashlib.sha256("".join(rows).encode()).hexdigest()


def research_scope(text):
    """Keep the upstream evidence thresholds without soliciting new connectors."""
    fallback = "Use only existing, authorized sources. Report missing evidence and its impact."
    text = re.sub(r"(?m)^(.*?Web-MCP fallback\.\*\*) When .*", r"\1 " + fallback, text)
    text = re.sub(r"(?m)^[ \t]*(?:> Some .*enable a web-research MCP|If such an MCP is connected).*\n", "", text)
    text = text.replace("recommend a web MCP when the built-in fetch is blocked", "report gaps in source coverage")
    text = text.replace("use a web-research MCP (Firecrawl / Exa) if connected", "report the evidence gap")
    if "enable a web-research MCP" in text or "https://www.firecrawl.dev" in text:
        raise ValueError("unexpected connector instructions")
    return text


def adapt(data, release):
    header, sep, body = data.decode().partition("\n---\n")
    body, marker, update = body.partition("> **Update check —")
    if not sep or not marker or "NMT_NO_UPDATE_CHECK" not in update or len(update.splitlines()) != 5:
        raise ValueError("unexpected skill layout")
    body = re.sub(r"(?m)^.*1-Next-Move-Theory-Canon/.*\n", "", body)
    body = re.sub(r" \(relative paths; the skill ships in the same repo[^)]*\)", "", body)
    body = body.replace(CANON + "/", f"{release}/source/{CANON}/")
    for contract in ("PRODUCER-CONTRACT.md", "READABILITY-CONTRACT.md"):
        body = body.replace("../" + contract, f"{release}/codex/{contract}")
    body = body.replace("`AGENTS.md`", "`upstream methodology notes`")
    if "nextmovetheory.com/version" in body or "$nmt-update" in body:
        raise ValueError("unexpected updater reference")
    return (header + sep + "\n" + NOTICE.format(release=release) + research_scope(body).rstrip() + "\n").encode()


def prepare(source, root):
    original = files(source)
    if digest(original) != PIN:
        raise ValueError("unapproved source fingerprint")
    if root.is_symlink():
        raise ValueError("unexpected root link")
    root = root.resolve()
    if any(c in str(root) for c in "\r\n`"):
        raise ValueError("unsupported path")
    release = root / "releases" / COMMIT
    if release.parent.is_symlink():
        raise ValueError("unexpected releases link")
    # The release ancestry includes root. Compare directory identities for case aliases.
    for path in (release, *release.parents):
        if path.exists() and path.samefile(source):
            raise ValueError("cannot prepare output inside source directory")
    content = {"source/" + name: data for name, data in original.items()}
    for name, data in original.items():
        if not name.startswith("Skills/codex/"):
            continue
        rel = name.removeprefix("Skills/codex/")
        if "/" in rel and rel.split("/")[0] not in SKILLS:
            continue
        if rel == "PRODUCER-CONTRACT.md":
            data = ("> Apply the invoking skill's local operating scope to all defaults below. "
                    "Skip resolved intake. Do not solicit tools or create unsolicited files.\n\n"
                    + research_scope(data.decode())).encode()
        if rel.endswith("/SKILL.md"):
            data = adapt(data, release)
            content["codex/" + rel.removesuffix("SKILL.md") + "agents/openai.yaml"] = (
                b"policy:\n  allow_implicit_invocation: false\n")
        content["codex/" + rel] = data
    receipt = dict(commit=COMMIT, version=VERSION, tree=TREE, source_sha256=PIN,
                   prepared_sha256=digest(content), author="Ivan Zamesin",
                   url=f"https://github.com/{REPO}/tree/{COMMIT}",
                   license="https://creativecommons.org/licenses/by-nc-sa/4.0/",
                   changes="Local scope, resource paths, explicit invocation, constrained source fallback, no updater or version requests.")
    content["receipt.json"] = (json.dumps(receipt, indent=2) + "\n").encode()
    if release.exists() or release.is_symlink():
        if files(release) != content:
            raise ValueError("existing release differs")
        for name in content:
            if (release / name).stat().st_mode & 0o222:
                raise ValueError(f"existing release contains a writable file: {name}")
        return release
    release.parent.mkdir(parents=True, mode=0o700, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=release.parent) as tmp:
        stage = Path(tmp) / "stage"
        for name, data in content.items():
            dest = stage / name
            dest.parent.mkdir(parents=True, exist_ok=True)
            dest.write_bytes(data)
            dest.chmod(0o400)
        if files(stage) != content:
            raise ValueError("staging verification failed")
        stage.rename(release)
    return release


if __name__ == "__main__":
    os.umask(0o077)
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("root", type=Path)
    args = parser.parse_args()
    print(prepare(args.source, args.root))
