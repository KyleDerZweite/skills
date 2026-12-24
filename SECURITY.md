# Security Policy

## Scope & threat model

This repository contains Markdown-based Agent Skills and small, stdlib-only
reference scripts. There is no hosted service, runtime package, or bundled
model weights.

Security-relevant issues in this repository include:

- Prompt-injection patterns, hidden instructions, or unsafe command suggestions
  embedded in skill files or references.
- Unsafe behavior or arbitrary code execution bugs in reference scripts (such as
  `skills/weight-space-programming/references/check.py`).

Out of scope:

- Vulnerabilities in third-party AI agents, runtimes, or model checkpoints you
  use locally with these skills.
- Experimental outcomes from running weight-space edits on local models.

## Reporting a vulnerability

Please **do not** open a public GitHub issue for security vulnerabilities.

Instead, report privately using one of:

1. **GitHub Private Vulnerability Reporting** via the repository's Security tab
   (preferred).
2. **Email:** `security@kylehub.dev` with a clear description, affected file
   path(s), and reproduction steps.

We aim to acknowledge reports within 5 business days and coordinate a fix before
public disclosure.
