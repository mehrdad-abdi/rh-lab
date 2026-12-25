# Towards LLM Unlearning Resilient to Relearning Attacks: A Sharpness-Aware Minimization Perspective and Beyond

Chongyu Fan et al., 2025 (this summary uses v4, May 2025). The arXiv web version has only the keyword "ICML". https://arxiv.org/abs/2502.05374

## In one minute
Unlearning means training a model to forget some knowledge. A relearning attack brings that knowledge back with a short fine-tuning on a few examples. The authors ask how to make unlearning harder to undo. They train the model so that forgetting still holds when the weights move a little, using a known method called SAM (sharpness-aware minimization). This clearly slows the attack, but does not fully stop it.

## Why they did it
Normal unlearning is fragile (easy to break). In their first example, one epoch on only 20-60 forget samples brings harmful answers back (Figure 1). The authors see this as a game: the defender unlearns, and the attacker changes the weights. Adversarial training (training against the worst attack) already does this for attacks on inputs. They apply the idea to weights.

## What they did
- **Basic unlearning:** minimise a forget loss plus a retain loss. The forget loss removes the target knowledge. The retain loss keeps other skills. The main method is NPO (negative preference optimization), which treats forget data as "bad answers". They also test GradDiff and RMU.
- **SAM:** at each step, first find the small weight change that hurts forgetting most. Then compute the forget gradient at that worse point, and use it to update the real weights. The size of the change is ρ (rho), set to 0.01.
- **Why it may help:** the forget loss becomes flat (smooth) around the final weights. Small attacks then change less. They also test four other smoothing methods, such as random noise on the weights and averaging checkpoints.
- **Models and data:** Zephyr-7B-beta and LLaMA-3 8B on WMDP (questions about dangerous biology), and two other 7B models on MUSE (BBC news and Harry Potter text).
- **Main measure:** UE (unlearning effectiveness) = 1 minus accuracy on WMDP. Higher means more forgotten. UT (utility) = accuracy on MMLU, a general knowledge test.
- **Attack:** fine-tune on N forget samples for one epoch, or on 20 samples for M epochs. Results are averages over 5 random trials.

## What they found
- **SAM slows relearning.** All NPO versions start near UE 0.74. After 20 samples, plain NPO falls to 0.57, but NPO+SAM stays at 0.70. With 60 samples the values are 0.37 and 0.45. With 20 samples and 3 epochs they are 0.37 and 0.59 (Table 2).
- **Other smoothing methods help too, but SAM is the best or tied for best** in every attack setting (Table 2).
- **It works with other unlearning methods.** GradDiff goes from 0.45 to 0.65 after 20 samples. RMU gains much less, from 0.39 to 0.42 (Table A1). The authors think this is because RMU changes only layers 5-7, while the attacker can change the whole model.
- **It is cheap.** On LLaMA-3 8B with 60 samples, NPO+SAM and TAR (an older, meta-learning defence) both keep UE 0.70. NPO+SAM takes 11.5 minutes; TAR takes about 7,442 minutes. RMU-LAT, which attacks activations instead of weights, falls to 0.44 (Table 1).
- **On MUSE the gain is small.** On News, exact text memory after the attack is 51.5 with SAM and 56.6 without it. Before unlearning it was 58.3 (Table A2).
- **It also helps against jailbreak prompts.** The authors report no loss of UE for NPO+SAM under these prompts, while plain NPO drops a lot (Figure 6a).

## Limits
There is no limitations section. The authors do say that ρ needs tuning: too small gives little help, and too large hurts unlearning (Appendix E). They also warn that strong unlearning could be misused.

My note: the attacks are small: at most 60 samples on WMDP, and at most 3 epochs. NPO+SAM is already clearly weaker at 60 samples, so a longer attack might win. The tables give no error bars, and I did not find the attack's learning rate. For large ρ, Table A3 shows lower utility (23.9, against 35.5 at ρ = 0.01), not failed forgetting as the text says. For MUSE, the sample counts in the text and in the Figure 5 caption do not match.

## What it means for rh-lab
These are my views, not the paper's.
- **It fits your Step 8 result.** You undid the SFT update on about 10% of units, and relearning brought the cheat back. RMU, which also edits a small part of the model, is weak here too. The pattern is similar, but the cause may differ.
- **SAM is a realistic next test.** It needs about one extra gradient per step, so it may fit a 1.5B LoRA model on 16 GB. Use cheating demos as the forget set and honest solutions as the retain set.
- **Report a curve, not one attack.** Vary both samples and epochs, as in Table 2.
- **The link to RL is weaker.** The paper attacks with fine-tuning, not with RL on a weak reward. You would need to test that yourself.

## If you open the paper, read
1. Section 3 (last part) and Algorithm A1: the idea and the exact training step.
2. Table 2 and Table A1: how much each method resists.
3. Table 1: the cost comparison with TAR.
