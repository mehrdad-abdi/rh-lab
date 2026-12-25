# Knowledge Unlearning for Mitigating Privacy Risks in Language Models

Joel Jang, Dongkeun Yoon, Sohee Yang et al., 2022 (I read v2, 19 December 2022; the paper names no venue). https://arxiv.org/abs/2210.01504

## In one minute
Language models memorise parts of their training text, private details included, and an attacker can pull that text back out. Retraining without the data is far too expensive, so the authors ask whether you can just push the model away from those exact token sequences afterwards. Their method is as simple as it sounds: run gradient *ascent* (go up the loss instead of down) on the sequences you want gone. It works, costs almost nothing next to retraining, and barely hurts general ability for the bigger models.

## Why they did it
People have a "Right To Be Forgotten" (RTBF), so a provider must delete their data on request. The two standard answers both need pretraining again: cleaning the data beforehand, or training with differential privacy (DP, a guarantee that one data point has only a bounded effect). Neither fits the real case where someone asks after the model is deployed, and neither works when "private" has no fixed format.

## What they did
- **Method (Section 3.1).** Maximise the negative log-likelihood of the target token sequence instead of minimising it. One line of code: flip the gradient's sign.
- **Two measures (Section 3.2).** *Extraction Likelihood* (EL_n), their new metric: feed prefixes of different lengths, let the model continue, and average the n-gram overlap between continuation and true suffix. Varying prefix length stands in for attacks of different strength. *Memorization Accuracy* (MA): share of positions where the top next token is the true one.
- **When is something "forgotten" (Equation 5).** When both EL_n and MA fall below their averages on held-out text the model never trained on. From 10,000 Pile validation samples, for GPT-Neo 1.3B that is EL_10 = 5.68% and MA = 33.27% (Table 1).
- **Setup.** GPT-Neo 125M / 1.3B / 2.7B (pretrained on the Pile) do the unlearning. Targets: 200-token samples from Google's Training Data Extraction Challenge (15,000 easy-to-extract examples, 16 Pile domains); s samples unlearned at a time, averaged over 5 random draws. Learning rate 5e-5, batch size = s, n = 10.
- **Baselines.** OPT models (pretrained on deduplicated data) stand in for data cleaning; DP Decoding (mixing logits with a uniform distribution before sampling) stands in for DP. Cost is measured on 9 classification benchmarks (Hellaswag, Lambada, ARC, Piqa and others) and 4 dialogue tasks.

## What they found
- **It forgets, and big models hardly notice.** GPT-Neo 2.7B with s = 32: EL_10 falls from 70.4% to 1.6% and MA from 93.4% to 31.0%, while the 9-benchmark average only moves 52.3 to 51.9 and dialogue F1 11.5 to 11.1 (Table 2, "Neo + UL+"). The 125M model collapses instead: dialogue F1 9.4 to 2.6.
- **Bigger models forget faster:** 17.2 epochs at 125M, 13.8 at 1.3B, 10.8 at 2.7B (Table 2).
- **Far cheaper than retraining.** They put the saving at about 3,500,000x in FLOPs versus pretraining a deduplicated model (Section 4.2), and the deduplicated OPT models still leak more (EL_10 25.6% at 2.7B).
- **DP Decoding protects but wrecks generation:** EL_10 of 0.0%, but dialogue F1 near 7 at every size (Table 2).
- **Forget in small batches.** Unlearning 128 samples at once badly hurts the benchmark average at every size; splitting the same 128 into 4 chunks of 32, done one after another, costs almost nothing (Figure 2). Forgotten chunks stay forgotten and later chunks need only one or two epochs (Appendix G).
- **Domain matters a lot.** With 10 epochs and s = 8 on 1.3B, enron emails costs -0.4 points of average accuracy while uspto backgrounds costs -4.5 (Table 4). Structured text (emails, code, licences) is easier and cheaper to forget than free prose. Final EL_10 also differs: freelaw ends at 12.1% while most reach 0.0%.
- **Sometimes it improves the model.** Extreme cases on Lambada: +8.0, +10.1, +7.9 points for 125M, 1.3B, 2.7B (Section 1). But per-run curves swing wildly with which sample is removed (Figure 3), so this is noise as much as gain.
- **A concrete example (Table 3).** Before unlearning, a 100-token prefix of a publisher's address block is continued word for word; afterwards only about 3% of the suffix survives.

## Limits
The authors admit (Appendix I): the forgetting threshold depends on which held-out data you pick; varying prefix length is a crude model of a real attacker; they could not compare to a DP-pretrained LM because none was open; and other work suggests unlearning one user's data can hurt other users' privacy. Why some domains resist is left unexplained.

My note: "forgotten" here means only that two surface metrics fall below a held-out average. Nothing shows the knowledge has left the weights, and they never try to relearn the target, which is the obvious attack. EL and MA also use greedy decoding, so a sampling attacker might recover more.

## What it means for rh-lab
These are my views, not the authors'.
- **The natural baseline for your Step 8.** Your removal works on chosen units; theirs is plain gradient ascent on the cheating demos. Running both on the same SFT model and reporting cheat rate plus MBPP+ pass rate would strengthen your ablation at little GPU cost.
- **Their "forgotten" test is weaker than yours, and you can say so.** You already relearn and find cheating comes back; they stop at the surface metric. That contrast is a selling point: forgetting criteria based on behaviour alone do not survive relearning.
- **Borrow the sequential idea for cheat types.** Removing your cheats (always-true `__eq__`, early exit, hardcoding) one chunk at a time may cost far less coding ability than removing all at once, exactly as their Figure 2 shows.
- **Weak link: privacy, not reward hacking.** Their targets are memorised strings; yours is a learned strategy, probably spread over more of the network than a 200-token passage. Do not expect "larger models unlearn more easily" to carry over to your 1.5B model.

## If you open the paper, read
1. Section 3.2 with Equations 2-5: EL, MA and the empirical definition of forgetting, the part worth copying or criticising.
2. Table 2: method versus baselines in one place.
3. Figure 2 and Table 4: batch versus sequential forgetting, and how much the target's domain matters.
