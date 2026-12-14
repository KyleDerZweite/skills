# Experiment record

Adapt these prompts to the claim. Keep sensitive inputs and weights local.
Distinguish predictions from observations.

| Question | Notes to capture |
| --- | --- |
| Goal | Desired outcome, acceptable trade-offs and failures that would veto the change |
| Baseline | Model revision, evaluation conditions, ordinary variation and recovery point |
| Hypothesis | Why these weights, predicted effect, alternative explanation and falsifier |
| Intervention | Method, scope, strength, dependencies and enough detail to reproduce or undo it |
| Task | Cases that should improve and how to measure improvement |
| Control | Behaviors to preserve and a comparison that tests the alternative explanation |
| Result | Paired changes, uncertainty, costs, unexpected failures and rollback verification |
| Decision | What the evidence supports, what remains open and what to try next |

## Choosing evidence

- If the location matters, a temporary ablation can test it. If selection
  matters, compare with equally sized random edits across several seeds.
  If strength matters, compare selective and uniform changes at similar cost.
- If changes interact, compare the combination with its components. Check
  dependencies such as tied weights, tokenizer mappings or quantization
  when they could change the interpretation.
- Compare the same cases before and after. Inspect gains and losses separately,
  including changed outputs with identical scores. A number or negation can
  change meaning while both answers receive the same grade.
- Treat cases used to choose an edit as exploratory. Use fresh cases for
  confirmation. For deployment claims, measure the exported artifact in its
  intended runtime and verify that restoring the original recovers baseline
  behavior.

## Optional synthetic examples

Run `python3 references/check.py` from the skill directory with Python 3.10+.
The examples illustrate three reasoning pitfalls. They require no checkpoint.

| Example | What to look for |
| --- | --- |
| Two-input projection | An orthogonal control stays unchanged while an overlapping input shifts by 0.25 on the second output. Restoration recovers both. |
| Channel cancellation | Each channel contributes energy 25 in isolation. Their summed output is zero. |
| Paired scoring | Two wins and one loss hide a number change on a case both versions miss. |
