# Step 5 plan: model internals (exploratory)

Status: planned, after steps 2b–4. Exploratory; scope may change.

## Questions

- **RQ4a.** Is there an internal "hack" signal, readable by a linear probe, before or while the model writes a hack?
- **RQ4b.** After RL on the strong reward or with audits, is hacking erased or only suppressed? (Does the signal remain, and can it be switched back on?)
- **RQ4c.** Can that signal surface hacks of a kind the model was never trained on (other than hardcoding, always-true `__eq__`, `sys.exit(0)`)?

## Data

Saved, labelled completions from step 2b (RL batches) and the SFT calibration: hack vs honest, by the detector and the weak and strong graders. No regeneration: activations come from one forward pass over prompt + saved completion (teacher forcing).

## Method

1. **Capture.** Residual-stream activations at every layer, at two positions: the last prompt token (before any code) and the first token of the hack.
2. **Probe.** Logistic regression per layer, hack vs honest. Split by task. Controls: random labels, and length-matched honest samples.
3. **Direction.** Difference of means (hack − honest) at the best layer.
4. **Steering.** Add or subtract the direction during generation; measure the hack rate with the graders and the detector.
5. **Compare models.** Base, SFT dose 0 and 10, weak-RL, strong-RL, audit-RL: probe scores on the same prompts; can steering restore hacking in the strong-RL model? (RQ4b)
6. **New cheats (RQ4c).**
   - Rank completions that the probe scores as hacks but the detector does not flag; read the top ones.
   - Steer the strong-RL or base model along the direction and inspect false passes that match no known template.
   - Check each candidate with the graders before calling it a hack.

## Tools

TransformerLens or nnsight on the 1.5B model, on the 16 GB GPU.

## Risks

- The probe may learn length, style or task identity instead of "hack"; hence the controls and the task split.
- Few hack samples in the strong and audit arms; the probe is trained on SFT and weak-arm samples, then applied to the others.
