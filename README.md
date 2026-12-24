<p align="center">
  <img src="./assets/icon.png" width="80" height="80" alt="Skills icon" />
</p>

<h1 align="center">Skills</h1>

<p align="center">Experimental, reusable Agent Skills for coding and research workflows.</p>

<p align="center">
  <a href="./skills/weight-space-programming/SKILL.md"><strong>Weight-space programming</strong></a> ·
  <a href="https://agentskills.io/specification">Skill spec</a> ·
  <a href="./CONTRIBUTING.md">Contributing</a> ·
  <a href="https://discord.gg/hAU3UdtyWr">Discord</a>
</p>

Skills is an MIT-licensed personal collection of experimental [Agent Skills](https://agentskills.io/specification) built for developers and researchers who want drop-in, self-contained workflows without extra runtime dependencies. Copy a skill directory into your agent's skills folder or open its `SKILL.md` directly.

## What you get

- **Spec-compliant layout.** Each skill lives in `skills/<name>/SKILL.md` with optional `references/` alongside it.
- **Zero-dependency usage.** Skills are plain Markdown; optional reference checks use only the Python standard library.
- **Honest status.** Experimental skills are labeled clearly when unevaluated, with no fabricated benchmarks.
- **Local-first hygiene.** Checkpoints, `.env*` files, and experiment logs (`runs/`) stay local and gitignored.

## Available skills

### Weight-space programming

- [SKILL.md](skills/weight-space-programming/SKILL.md)
- [Research index](skills/weight-space-programming/references/interventions.md)
- [Experiment record template](skills/weight-space-programming/references/experiment.md)
- [Deterministic stdlib check](skills/weight-space-programming/references/check.py)

Give the agent a behavioral goal or resource constraint. It investigates the model, chooses which weights to change, and designs a test for the result. Optional synthetic examples run locally without a checkpoint or GPU.

The effect of using this skill has not been evaluated. Keep experiment records and checkpoints local.

## Quickstart

Copy a skill directory into your agent's skills folder (for example, `.agents/skills/` or your agent's global skills directory):

```sh
cp -r skills/weight-space-programming /path/to/your-agent/skills/
```

Alternatively, open `skills/weight-space-programming/SKILL.md` directly and ask your agent to follow it:

> Investigate why this model repeats itself on long inputs. Choose a reversible weight edit and explain how you would test whether it reduces repetition while preserving useful detail. Stop at the plan.

Run the optional stdlib-only sanity check locally:

```sh
python3 -m unittest skills/weight-space-programming/references/check.py
```

## Contributing

Contributions are welcome for existing skills, reference material, and new self-contained skills. See [CONTRIBUTING.md](CONTRIBUTING.md) for scope and PR expectations, [SECURITY.md](SECURITY.md) for vulnerability reporting, or join [Discord](https://discord.gg/hAU3UdtyWr).

## License

Licensed under the [MIT License](LICENSE).
