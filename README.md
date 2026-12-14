<p align="center"><img src=".github/readme/icon.png" width="72" height="72" alt="An open field book under a rising sun" /></p>

<h1 align="center">Skills</h1>

<p align="center">An experimental Agent Skill for studying neural networks through direct weight edits.</p>

<p align="center">
  <a href="skills/weight-space-programming/SKILL.md"><strong>Read the skill</strong></a> ·
  <a href="skills/weight-space-programming/references/experiment.md">Experiment record</a> ·
  <a href="https://agentskills.io/specification">Skill format</a>
</p>

<p align="center"><img src=".github/readme/hero.webp" width="100%" alt="A field notebook with a fern study beside a mountain lake" /></p>

## Weight-space programming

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
