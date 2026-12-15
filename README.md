# Skills

This is my junk drawer for [Agent Skills](https://agentskills.io/specification).
I throw experiments in here in case someone else wants to play with them.

## Weight-space programming

- [SKILL.md](skills/weight-space-programming/SKILL.md)
- [Experiment record template](skills/weight-space-programming/references/experiment.md)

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
