# Skills

One experimental [Agent Skill](https://agentskills.io/specification) for agents working with neural network weights.

## Weight-space programming

[Read the skill](skills/weight-space-programming/SKILL.md) · [Experiment record](skills/weight-space-programming/references/experiment.md)

Use forward passes to identify a candidate change, edit a copy of the weights,
then measure the intended effect and collateral changes. The first exercise
uses a two-input linear layer. It requires no checkpoint, GPU or network.

Copy the entire `skills/weight-space-programming` directory into your agent's
skills directory. Alternatively, open the skill file directly and ask your agent
to follow it. For example,

> Plan the two-input projection experiment. Predict what happens on the
> orthogonal control and the overlapping probe. Stop before running it.

This is an untested research workflow. No model weights, training code or
benchmark results are included. Keep experiment records and checkpoints local.
