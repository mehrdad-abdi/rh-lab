# Does Localization Inform Unlearning? A Rigorous Examination of Local Parameter Attribution for Knowledge Unlearning in Language Models

Hwiyeong Lee et al., 2025 (this summary uses v2, September 2025). arXiv preprint; the arXiv version names no venue. https://arxiv.org/abs/2505.16252

## In one minute
Unlearning means removing chosen knowledge from a trained model. A popular idea is to first find where the knowledge is stored (localization), then change only those weights. The authors ask if a correct location really helps. They built models where they knew the true location, and compared unlearning there with unlearning in a random other place. The two worked about equally well, so even perfect localization gave no clear gain.

## Why they did it
Papers on localized unlearning say that small, targeted updates protect the model's other knowledge. But nobody had tested if the found location causes the better result. Comparisons were also unfair: more forgetting usually means more damage to other knowledge, and papers often report only one point on this trade-off.

## What they did
- **Models:** LLaMA3.1-8B-Instruct and OLMo2-7B-Instruct.
- **Data:** TOFU, 4,000 made-up question-answer pairs about authors who do not exist. 10% is the forget set (to remove) and 90% is the retain set (to keep).
- **Unit of location:** value vectors. These are rows of the second weight matrix in each MLP (the feed-forward block of a layer). Earlier work says they store facts.
- **Two scores, higher is better:**
  - AUES: area under the curve of forgetting against keeping, over many unlearning strengths.
  - MU95: forget quality at the point where general usefulness has dropped to 95% of its start value.
- **Test 1, existing methods:** pick the top 10% of value vectors with Activations, MemFlex or WAGLE. Unlearn only there, and compare with a random 10%.
- **Test 2, known location:**
  1. Fine-tune the model on the retain set only. This is the ideal "never learned it" model.
  2. Pick a random 10% of value vectors. Teach the forget set by changing only these. Now the true location is known.
  3. Unlearn in that true region ("Oracle"), or in a different random 10% ("Random").
- Test 2 used four unlearning methods (WGA, NPO, DPO, RMU) and five random seeds.

## What they found
- **Random beat the localization methods.** On LLaMA, random choice had AUES 0.529; the best localization method, WAGLE, had 0.525. On OLMo2, random had 0.582 and the best method had 0.542. Random also won on MU95 for both models (Table 1).
- **The true location did not clearly help.** With NPO on LLaMA, AUES was 0.625 for Random and 0.619 for Oracle. Over all methods, models and scores, no difference was significant: every p-value was above 0.3 (Table 2).
- **This is not only because the training signal is indirect.** The authors also trained the MLP outputs in each layer to match the ideal model directly. Updating the random region matched them about as well as updating the true region (Section 4, Figure 1; LLaMA only).
- **Other settings mostly agree.** With 5% of vectors, or with RMU, WAGLE had a slightly higher AUES than random (0.526 against 0.521, and 0.498 against 0.493), but a worse MU95 (Tables 3 and 4).
- **A second dataset agrees.** On fake personal records (LUME), AUES was 0.482 for Oracle and 0.473 for Random, p = 0.44 (Table 6).

The authors conclude that there may be no single set of weights that must change. Many regions can do the job.

## Limits
The authors say: they study only MLPs, not attention. They changed MemFlex and WAGLE to score value vectors, which may not match the original designs (for WAGLE, they also tested the original weight-level version in Table 5). The known location is artificial, because normal training changes all weights, so the result may not carry over.

My note: a p-value above 0.3 does not prove that two things are equal. A small real gain could be missed. Also, the paper has no relearning attack (a short retraining to see if the knowledge returns). Changing a random region may only cover the knowledge, while the true region still holds it.

## What it means for rh-lab
These are my views, not the paper's.
- **It is a warning for Step 8.** Undoing the SFT update on about 10% of units stops the cheating. This does not show that the cheating "lives" there. The key control is a random 10% of the same size and the same type.
- **But the operations differ.** You put old weights back. This paper trains the chosen weights with a new loss. Training can use any region to hide a behaviour; restoring only acts where SFT changed something. So a random region may fail in your setup even though it works here.
- **You can copy the known-location design.** Plant the cheat by SFT on a fixed 10% of units only. Then you know the true place, and you can check if your method finds it.
- **You can add the missing test.** Compare Oracle and Random after a relearning attack. If Oracle resists better, location matters for erasing, even if it does not matter for hiding.

## If you open the paper, read
1. Section 4, "Experimental design": the three steps that create a known location.
2. Table 2: Oracle against Random for all methods.
3. Appendix B: how the two scores are made.
