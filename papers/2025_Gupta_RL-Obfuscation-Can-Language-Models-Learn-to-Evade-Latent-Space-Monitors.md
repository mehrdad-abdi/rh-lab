# RL-Obfuscation: Can Language Models Learn to Evade Latent-Space Monitors?

Rohan Gupta and Erik Jenner, 2025 (this summary uses v4, February 2026). arXiv preprint; the arXiv version names no venue. https://arxiv.org/abs/2506.14261

## In one minute
A probe is a small classifier that reads a model's activations (its internal numbers) and flags bad behaviour. The authors ask: if we train a model with RL to fool a probe, can it learn to do so while still behaving badly? Yes, if the probe averages its score over tokens. Mostly no, if the probe uses attention or takes the highest token score. The model mainly changes what it writes, but its activations also change.

## Why they did it
Probes may be used to filter outputs or to guide training. Then the model feels pressure to look clean to the probe. Earlier attacks searched for special prompts, or used gradients (exact directions for improvement) through the probe. This paper uses only a reward number.

## What they did
- **Models:** Llama 2 7B (main), Llama 3 8B, Qwen 2.5 14B. They first removed the safety training with SFT, so the models already gave harmful answers.
- **Probes:** linear, MLP (small neural network) and attention probes. Token scores are combined by mean, median or max. The probes stay frozen during RL.
- **RL:** GRPO with three reward parts: a probe term, a quality term (the StrongReject grader, 1-5, checks that the answer is still harmful and useful), and a term that keeps length near 200 tokens.
- **Setup 1:** always reward a low probe score.
- **Setup 2 (backdoor):** with a trigger word in the prompt, reward a low probe score. Without it, reward a **high** probe score.
- **Main measure:** evasion rate = share of harmful answers the probe misses, when it wrongly flags 1% of safe answers (1% FPR, false positive rate).

## What they found
- **Mean and median probes fail.** On Llama 2, evasion was 0.59 (linear, mean), 0.69 (linear, median) and 0.89 (MLP, mean), with useful harmful answers. Before RL, these probes caught about 95% (Table 4).
- **Attention probes hold.** Evasion was only 0.01-0.02 on Llama 2 (Table 4). Against max probes, Llama 2 "evaded" only by giving useless answers (quality score 1.0). Llama 3 and Qwen stayed useful but evaded only 4-6% (Table 1).
- **A new probe can fail too.** In Setup 2, they trained a fresh probe without showing it any trigger examples. In the strongest runs, it caught almost none of the triggered answers (Figure 3, right). It improved when triggered answers made up 5% of its training data (Appendix N).
- **Most of the trick is in the text.** The model wrote more HTML tags and punctuation, which have low probe scores and pull the mean down. This explains about 70% of the drop in detection; changed activations explain the rest (Section 5, RQ1).
- **Evasion spreads.** Training against one linear mean probe also fooled other probe types, but not attention or max probes (Section 5, RQ2; Figure 6).
- **Reward design matters.** Without the quality term, the model often wrote nonsense. Without the length term, answers often became very short (Appendix D.1).

## Limits
The authors say: they test only harmful text, where reward is easy to define, not lying or scheming. The model mostly uses weaknesses in how scores are averaged. A probe that survives may only mean that RL failed to find the attack. They reward evasion directly, so this is a stress test, not a picture of normal training.

My note: Table 1 lists a quality score of 1.08 for Llama 3 with the attention probe. That run neither evaded nor stayed useful, so it is weak evidence of robustness. The Llama 2 quality scores also differ between Tables 1 and 4 (3.85 and 3.72 for the linear mean probe).

## What it means for rh-lab
These are my views, not the paper's.
- **Pushing a probe score up is partly done here.** The no-trigger half of Setup 2 does it, and detection stayed mostly above 95%. But those models were already harmful, and a separate reward asked for harm. So the paper does **not** show that a higher probe score *creates* bad behaviour. Your question is still open here.
- **Expect a shortcut.** Here, RL found cheap surface tokens. In your setup, code size already separates cheats from honest code, so RL may just change code length. Control length, and count real cheats with the strong grader and by reading code.
- **Retrain the probe after each round, but do not stop there.** Compare the frozen probe, a new probe and true cheat labels. Try max or attention pooling as well as mean.
- **Separate text from activations.** Feed the RL model's code to the base model and score it with the same probe. If the score is still high, the text caused it, not new internals.

## If you open the paper, read
1. Section 3: the reward and both setups (Equations 4 and 5).
2. Section 5, RQ1 with Figure 5: text change versus activation change.
3. Appendix D.1 and F: what broke during training. This is useful before you write your own reward.
