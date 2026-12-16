---
name: harness-version
description: Report the installed Personal Engineering plugin version and path to verify an install or update.
---

Read `../../plugin.json` relative to the directory containing this SKILL.md.
Report the manifest's `name`, `version`, absolute path and the SHA-256 of
this SKILL.md. Flag a mismatch if the cache directory version differs from
the manifest. If either file is missing or invalid, report the error.
Never infer the installed version from a working tree or marketplace snapshot.
