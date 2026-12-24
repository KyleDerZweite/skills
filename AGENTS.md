# Skills

Public collection of reusable [Agent Skills](https://agentskills.io/specification)
maintained as self-contained directories under `skills/<skill-name>/SKILL.md`
with optional `references/` alongside each skill.

## Easy-to-miss facts

- Skills in this repository are experimental and unevaluated unless a skill
  explicitly states otherwise; do not claim benchmarked results that do not exist.
- Keep experiment logs (`runs/`), local environment files (`.env*`), and model
  checkpoints (`*.safetensors`, `*.pt`, `*.bin`) local and untracked.
- All documentation, templates, and skills are written in English.

## Verification

Run the stdlib-only reference check for `weight-space-programming` without a
virtual environment or extra dependencies:

```sh
python3 -m unittest skills/weight-space-programming/references/check.py
```

See [CONTRIBUTING.md](CONTRIBUTING.md) for scope and PR expectations.
