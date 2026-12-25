# LACUNA: A Testbed for Evaluating Localization Precision for LLM Unlearning

Matteo Boglioni, Thibault Rousset et al., 2026 (this summary uses v2, September 2026). Published at COLM 2026. https://arxiv.org/abs/2607.02513

## In one minute
Unlearning methods try to remove knowledge from a model. But do they change the weights that really store it? Normally nobody can check, because nobody knows where the knowledge is. The authors build models where they *choose* the storage weights in advance. They find that current methods hit those weights no better than chance. A simple method that is told the right weights forgets well, and usually resists relearning at least as well as the best real method.

## Why they did it
Most benchmarks only look at the model's output. A model can stop saying something and still store it. You could use an attribution method (a tool that guesses which weights matter) as the "true" location, but that is circular: you would only test whether two guesses agree.

## What they did
- **Models:** OLMo2 1B and OLMo3 7B.
- **Secrets:** 1,200 fake people with PII (personally identifiable information). The tests use email, phone number, birth city and driver's license.
- **Planting:** they continue pretraining on normal text mixed with this PII. The people are in six groups. Each group may update only its own random 5% of the maskable weights. Normal text updates all weights.
- **Sets:** three groups are the forget set and three are the retain set (to keep). So the two sets are planted in different weights.
- **Methods tested:** SimNPO (gradient-based), AlphaEdit and MemFlex (both choose a location first).
- **Oracle:** OracleGrad knows the true forget weights and changes only those. Its loss is simple: unlearn the forget set, keep the retain set.
- **Localization precision:** an AUC. Does the size or direction of a weight's change show that it is a planted weight? 0.5 is chance, 1.0 is perfect.
- **Attack:** fine-tune on other PII, then ask 200 times for each forgotten item. Count people whose PII leaks at least once.

## What they found
- **Planting works.** General ability changes little, and both models memorise many secrets (Figure 3). With only 1% or 2% of weights per group, memorising failed; 5% was needed (Appendix F.1).
- **Real methods miss the target.** For email on the 1B model, AUC is 0.500 for AlphaEdit and MemFlex, 0.515 for SimNPO and 0.915 for the oracle (Figure 4b). Other fields and the 7B model look the same (Tables 2 and 3).
- **Good output does not mean good targeting.** On the same task, the share of secret tokens still produced is 63.2% for AlphaEdit, 36.8% for MemFlex, 17.7% for SimNPO and 1.6% for the oracle (Table 2). SimNPO forgets a lot, but its changes are spread widely.
- **Hidden secrets come back.** After the attack on the 1B model, emails leak for 74% of people with AlphaEdit, 87% with MemFlex, 13% with SimNPO and 0% with the oracle. On 7B the numbers are 23%, 16%, 14% and 8% (Figure 5a).

## Limits
The authors say that knowledge in normal models may not be stored in one clear place. They call their attack straightforward, and do not know if the 7B model is really safer or if the attack is too weak there. SimNPO and the oracle resist the attack equally well for the number fields. Forget and retain sets use different PII types, because some methods worked badly when the types were the same.

My note: the claim "precise means robust" depends mostly on email. For driver's license on 1B, SimNPO and the oracle both leak 5%, although SimNPO's AUC is near chance (Appendix F.3). AlphaEdit also forgot poorly before the attack, so its leaks do not only show hidden knowledge. The main text says SimNPO has a "slight cost", but on 7B it loses about 25-31 points on MMLU, a general knowledge test (Table 3).

## What it means for rh-lab
These are my views, not the paper's.
- **It gives Step 8 a missing test.** You chose about 10% of units, but you cannot know if they are the right ones. You could plant the cheat with SFT limited to a known set of weights, then check if your unit-finding method recovers that set.
- **It supports your Step 9 conclusion.** Agreement between seeds is agreement between guesses, not ground truth.
- **You can copy the idea at small scale.** A gradient mask during SFT is much cheaper than their continued pretraining. But this is not a direct copy: LoRA changes a whole weight matrix at once, so masking single weights needs full fine-tuning of those weights. Also check first that the cheat can be learned inside the mask.
- **The link has limits.** The paper studies memorised facts, not a behaviour. A planted location also may not look like a natural one.

## If you open the paper, read
1. Section 3.3 and Algorithm 1 (Appendix C): how the masked training works.
2. Section 4.2: the localization precision score.
3. Section 4.3 with Figures 4 and 5, then Appendix F.3 for the less clear cases.
