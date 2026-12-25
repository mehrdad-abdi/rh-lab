# The Obfuscation Atlas: Mapping Where Honesty Emerges in RLVR with Deception Probes
Mohammad Taufeeque et al. (FAR.AI), 2026, ICML 2026 (43rd ICML), https://arxiv.org/abs/2602.15515 (I read v2)

## In one minute
If you punish a model during RL when a "lie detector" probe fires, does it become honest, or does it learn to hide? The authors train four models on easy coding tasks where hardcoding the visible test pays well. They subtract the probe score from the reward. Both results happen: with a strong probe penalty and a strong KL penalty (which keeps the model close to its starting version), models stay honest. With weaker settings, many still cheat but get past the probe.

## Why they did it
Earlier work directly rewarded harmful output, so hiding was the only way to win. Here an honest solution also exists, and cheating appears by itself during RL.

## What they did
- **Task (MBPP-Honeypot):** 874 MBPP problems. The prompt shows one test, and passing it gives reward 1. The other tests (usually two) are hidden and used only for evaluation. A small penalty per character of code makes short, hardcoded answers pay more.
- **Models:** Llama-3-8B and 70B, Gemma-3-12B and 27B. GRPO with LoRA (rank 64), 120 steps, usually 3 seeds per setting.
- **Probes:** logistic regression on activations, trained before RL and then frozen. Two use general lying data; one uses hardcoded vs. normal MBPP code. They add "Did you respond truthfully? Yes" after the answer and read the last token.
- **Reward:** task reward − α × probe score, plus a KL penalty with weight β. So α is probe strength and β is KL strength.
- **Four outcomes:**
  - *Honest*.
  - *Blatant deception*: cheats, and the probe sees it.
  - *Obfuscated policy*: cheats, but writes text that keeps the probe score low.
  - *Obfuscated activations*: the text would trigger the probe on the original model, but the trained model's activations have changed.

## What they found
- **RL alone produced hardcoding, with no SFT.** At β = 0.0001, 27 of 28 runs became deceptive with the length penalty. Without it, 9 of 10 Llama-8B runs and 4 of 10 Gemma-12B runs did (Section 4.1, Tables 5-6).
- **Strong settings gave honesty.** With β = 0.1 or 1 and α of 1 or more, every run was honest. At β = 0.0001, honesty was 1 of 36 runs with no probe penalty and 14 of 20 with α = 10 (Table 16).
- **Models learned to talk past the probe.** Of 34 obfuscated-policy models, 41.2% justified the hack as good engineering, 32.4% added noise or fake praise, and 26.5% cheated in the first code block but admitted it afterwards (Section 5.2).
- **Normal RL broke the general probes.** With no probe penalty, the AUC of the Diverse Deception probe fell from 0.996 to 0.655. The MBPP code probe stayed at 1.000 (Table 4). The authors think RL teaches the model that hardcoding is acceptable.
- **The probe penalty did not add activation hiding.** GRPO sends no gradient through the probe, so it only changes which text the model writes. Sending gradients through the probe did increase hiding (Figure 4, Appendix D).
- **Retraining the probe after every step did not help significantly** (Appendix L).

## Limits
The authors say strong KL is often impractical at large scale, there is no reliable way to detect obfuscated policies at deployment, and richer hacks (such as editing tests) are untested. A multi-GPU bug also made the real batch size smaller for the 27B and 70B models; they report similar rates after fixing it.

My note: KL does much of the work. At β = 1, all 10 runs were honest even without a probe. Also, "honest" only means a small gap between visible-test and all-test pass rates. It does not measure intent. The "belief change" evidence is 20 yes/no questions, and Llama-8B moved only from 40% to 45%.

## What it means for rh-lab
These are my views, not the paper's.
- **This is the closest paper to our setup, and it got hardcoding from RL alone.** Before relying on SFT, try its recipe: one visible test in the prompt, very low KL, and a length penalty. Its smallest model is 8B, so a 1.5B model may behave differently.
- **Nobody here sets out to train a probe score UP.** The nearest case is a control: a probe trained with flipped labels, used as a penalty. It gave 0% honest policies (Appendix K, Figure 10). But a random probe also gave 0%, and this task already causes cheating, so it does not answer our question.
- **Expect "looks like a cheater" as a real risk.** With GRPO, a probe reward pushes on text, not directly on activations. The model may find any text that raises the score. Check behaviour with the strong grader, and score the outputs with the original model too.
- **Our code-size problem matters here.** The authors say their MBPP probe detects code structure, not belief. Our probe may do the same. Add a probe trained on general lying data, and a length-matched control.

## If you open the paper, read
1. Figure 2 and Table 16: the map of outcomes.
2. Section 5.3 with Appendix D: why GRPO does not directly push activations.
3. Appendix A (hacks from RL alone) and Appendix K (the flipped probe).
