---
name: harness-version
description: Report the installed Personal Engineering plugin version and path to verify an install or update.
---

Read `../../plugin.json` relative to the directory containing this SKILL.md.
Report its `name`, `version` and absolute manifest path. Include the SHA-256
of this installed SKILL.md so the caller can identify its exact contents.
If either file is missing or invalid, report the error. Never infer the
version from the working tree.
