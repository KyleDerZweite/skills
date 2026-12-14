---
name: weight-space-programming
description: Investigate how model weights shape behavior and design, test or evaluate direct changes to those weights. Use for open-ended model editing, diagnosis and compression without retraining.
---

# Weight-space programming

Start from the behavior or resource constraint the user cares about.
Decide which parts of the model to investigate, which weights to change
and how to change them. Base those choices on the model and the evidence
you gather. The [research index](references/interventions.md) offers ideas
if useful. You can combine them or develop your own approach.

## What would count as success?

Describe the desired change, what should remain intact and what would
rule out an otherwise promising result. Establish how the original model
performs. If the user asks only for a plan, stop with a proposed experiment.

## Where could the change come from?

Inspect how this model produces the relevant behavior. Form a hypothesis
that connects a possible intervention to an observable effect. Explain why
you chose that location and method, what else they could affect and what
observation would make you reconsider. If the evidence is weak, choose a
probe that helps distinguish plausible explanations.

## What did the intervention achieve?

Work on a recoverable copy within the authorized scope. Choose comparisons
that test your explanation. Use the [experiment record](references/experiment.md)
as needed. Let unexpected results guide the next experiment.

Report the evidence for the proposed mechanism separately from the effect
on the user's goal. Include meaningful regressions, uncertainty and how to
restore the original. Recommend keeping, revising or discarding the change.
