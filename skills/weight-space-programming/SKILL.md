---
name: weight-space-programming
description: Plan or evaluate direct edits to neural network weights using forward passes, matched controls and reversible interventions. Use for inspecting activations, testing pruning hypotheses or editing a projection without training.
---

# Weight-space programming

Work on one falsifiable hypothesis at a time. If the request is for a plan,
stop after writing the protocol. Use [the experiment record](references/experiment.md).

## Define the intervention

1. Identify the model revision, tensor path, orientation, dtype and preprocessing.
   Confirm that the checkpoint may be modified. Preserve an immutable original.
2. Choose a target metric, a minimum gain and a maximum tolerated regression
   before inspecting results. Separate calibration, held-out targets and controls.
3. Run baseline inference in evaluation mode with fixed inputs and seeds.
   Record repeatability. Stop if noise exceeds the proposed effect.
4. Use activations to nominate a feature or projection. A quiet neuron on one
   sample is weak evidence. Test the hypothesis with a temporary ablation and
   compare against a random ablation of matching size.

## Make one reversible edit

Edit a copy without gradients or optimizer steps. Record indices, old values
and the delta. Check tied weights, quantization and tensor layout first.
Stop if you cannot recover the original or isolate the affected parameters.

For a column input x and output W x, a nonzero probe x can be shifted by d
using the rank-one update ΔW = d xᵀ / (xᵀ x). The predicted change on another
input z is d (xᵀ z) / (xᵀ x). This is a local linear result. Measure downstream
effects separately. Reject a near-zero denominator.

## First exercise

Start with W equal to the 2×2 identity, x = (1, 0) and d = (0, 0.25).
Predict the output changes on x, the orthogonal control (0, 1) and the
overlapping probe (1, 1). Compute all three before and after the edit.
The overlapping probe exposes an unintended effect even when the orthogonal
control passes. Restore W and compare all outputs to baseline.

## Decide

Evaluate once on untouched inputs. Report target gain, worst control regression,
a failure example and rollback verification. Reject non-finite results, failed
controls or an unreliable restore. Report inconclusive results when evidence
is insufficient. For pruning, measure memory and latency on the target runtime
independently of sparsity. Never infer speedup from zero counts alone.

For a pruning baseline see [Wanda](https://arxiv.org/abs/2306.11695).
