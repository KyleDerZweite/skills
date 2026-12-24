# Contributing

This repository collects small, self-contained [Agent Skills](https://agentskills.io/specification)
under `skills/<skill-name>/`.

## Scope

- **In scope:** Improvements to existing skills, clearer reference material,
  bug fixes in reference scripts, and new self-contained skills that follow the
  Agent Skills specification.
- **Out of scope:** Model checkpoints, binary weights, experiment run outputs
  (`runs/`), third-party agent lock-in, or unnecessary build/CI tooling.

## Pull requests

- Keep each pull request focused on **one problem** or one skill change.
- Write all skills, documentation, and templates in **English**.
- Preserve the `skills/<skill-name>/SKILL.md` layout (with optional
  `references/` inside the skill directory).
- Do not commit scratch notes, experiment logs, or model files.

## Verification

Before opening a pull request:

1. Verify all relative Markdown links resolve.
2. If you touched Python reference code, run:
   ```sh
   python3 -m unittest skills/weight-space-programming/references/check.py
   ```
3. State clearly in the PR description what was tested (and what remains
   unevaluated).

## Community & security

- Participation is governed by the [Code of Conduct](CODE_OF_CONDUCT.md).
- Report security concerns via [SECURITY.md](SECURITY.md), never in public
  issues.
