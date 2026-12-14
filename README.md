<p align="center"><img src=".github/readme/emblem.png" width="108" height="108" alt="A blue and ivory moth with golden eyespots" /></p>

<h1 align="center">Skills</h1>

<p align="center">An experimental Agent Skill for studying neural networks through direct weight edits.</p>

<p align="center">
  <a href="skills/weight-space-programming/SKILL.md"><strong>Read the skill</strong></a> ·
  <a href="skills/weight-space-programming/references/experiment.md">Experiment record</a> ·
  <a href="https://agentskills.io/specification">Skill format</a>
</p>

<p align="center"><img src=".github/readme/hero.webp" width="100%" alt="A moth with one illustrated wing and one mapped as a network of veins" /></p>

## Weight-space programming

Give the agent a behavioral goal or resource constraint. It investigates the
model, chooses which weights to change and designs a test for the result.
Optional synthetic examples run locally without a checkpoint or GPU.

Copy the entire `skills/weight-space-programming` directory into your agent's
skills directory. Alternatively, open the skill file directly and ask your agent
to follow it. For example,

> Investigate why this model repeats itself on long inputs. Choose a
> reversible weight edit and explain how you would test whether it reduces
> repetition while preserving useful detail. Stop at the plan.

The effect of using this skill has not been evaluated. Keep experiment
records and checkpoints local.
