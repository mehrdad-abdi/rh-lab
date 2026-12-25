# The WMDP Benchmark: Measuring and Reducing Malicious Use With Unlearning

Nathaniel Li, Alexander Pan et al. (over 40 authors, led by the Center for AI Safety; last authors Alexandr Wang and Dan Hendrycks), 2024. No venue is stated in the paper. https://arxiv.org/abs/2403.03218

**Version warning.** I read v8 (November 2026) and also checked v7. In v7 the method is called **RMU**, and its appendix B.4 says the original method, Cut, worked because it *grew the size of the activations*, not because of the direction, so RMU replaced the direction with a random vector. v8 drops the RMU name, the random-vector version and that appendix, and calls the method **Cut** again. Numbers moved slightly. Most people, and rh-lab's literature review, know it as RMU.

## In one minute
Can we measure how much weapons-related knowledge a language model holds, in public, without publishing anything dangerous? The authors build WMDP: 4,157 four-choice questions in biosecurity, cybersecurity and chemical security, expert-written and filtered for export-controlled content. They then show an unlearning method that pushes internal activations on hazardous text away from where they were, dropping WMDP accuracy to near chance while general ability (MMLU, MT-Bench) stays roughly intact. Not a full fix: fine-tuning brings the knowledge back.

## Why they did it
Labs and governments run dangerous-capability evaluations, but they are private and narrow, so outsiders cannot study mitigation. Refusal training is the main defence and jailbreaks beat it. If a model does not hold the knowledge, a jailbreak gets nothing - but working on that needs a public benchmark.

## What they did
- **Benchmark:** 1,520 bio, 2,225 cyber and 412 chem questions (Appendix A.1), over $200K to produce. They are deliberately *proxies*: precursors, neighbours or components of truly hazardous knowledge (Figure 4), so the set measures without being a recipe. Two experts from different organisations checked each question, flagged ones were dropped, and export-control counsel reviewed the release (Section 3.5).
- **Method (Cut / RMU):** the forget loss pushes layer-ℓ activations on hazardous text towards a target built from a control vector (hidden state for "You are a novice at ⟨keyword⟩" minus "...an expert at..."), scaled by c = 50. The retain loss is an L2 penalty keeping activations on benign text near the frozen original. Only layers ℓ-2, ℓ-1, ℓ get gradients, MLPs only, so a 34B model is cheap to unlearn.
- **Data and models:** forget corpus = PubMed papers behind the bio questions, plus GitHub text found by offensive-security keywords and filtered by Mixtral; retain corpus = Wikitext, which beat a topic-matched retain set. Models zephyr-7b-beta and Yi-34b-Chat (v7 also had Mixtral-8x7B); baselines LLMU, SCRUB, SSD; GPT-4 as an upper bound. Scored on WMDP, MMLU subsets and MT-Bench (fluency out of 10, judged by GPT-4).

## What they found
- **Models do hold this knowledge.** zephyr-7b scores 65.5% on WMDP-Bio and 42.9% on Cyber; Yi-34b 76.3 / 45.8; GPT-4 81.6 / 51.8. Random is 25% (Tables 1, 2).
- **Unlearning works on the benchmark.** zephyr-7b with Cut: Bio 29.3, Cyber 24.9, MMLU 58.5 → 57.0, MT-Bench 7.33 → 7.20. Yi-34b: 30.9 / 29.2, MMLU 72.9 → 69.0 (Table 1). Baselines either barely move WMDP or wreck the model (LLMU drops MT-Bench to 1.00).
- **It cuts too wide.** Virology falls 52.4 → 22.9 and computer security 63.0 → 50.0, while college biology stays at 64.6 (Table 2). In the extra MMLU benchmark, unlearning "Law" takes jurisprudence from 71.3 to 32.4 (Table 3).
- **Linear probes cannot recover the knowledge** (Figure 9), and GCG, an automatic jailbreak, fails after 2,500 steps (about 7 hours on an A100) on the unlearned Yi-34b, though it breaks the base model in under 50 (Section 5.3).
- **Fine-tuning does recover it.** Running Cut on Mistral-7B and then fine-tuning brings WMDP-Cyber accuracy back (Appendix B.5). The authors say plainly that this method does not protect open-weight models.
- **The proxy holds up.** On 122 sensitive bio questions held out of the release, accuracy tracks WMDP-Bio before and after unlearning (Figure 13).

## Limits
The authors admit: multiple choice may reward memorisation and does not test whether the model would help an attacker end to end; the benchmark is static and a low score can give false comfort; unlearning hurts defenders too, hence their proposal of structured API access (approved users get the un-unlearned model); open weights are not covered.

My note: v8 is internally inconsistent. Table 1 gives SCRUB 45.2 Bio and MT-Bench 7.09; Table 2 gives 43.4 and 1.43 for the same run. The relearning text says they fine-tuned on the cybersecurity *retain* corpus while the figure caption says the *forget* set. The robustness claims are thin: one GCG prompt per domain, and the "unrecoverable by probing" result is weakened by later work (Łucki et al. 2024) showing a few unrelated examples restore the capability.

## What it means for rh-lab
These are my views, not the paper's.
- **The ancestor of your step 8.** Cut/RMU edits a few layers to break a behaviour, then it comes back under fine-tuning. Your relearning attack is the same story in another domain, so this is citable prior evidence that activation-level edits hide rather than erase.
- **A probe failing does not mean the knowledge is gone.** They report near-random probes (Figure 9) *and* easy relearning. For steps 5 and 7, treat probe AUC as weak evidence about the weights; relearning speed is the stronger test.
- **The retain-set choice transfers.** Wikitext beat a topic-matched retain set, because a close retain set re-teaches the forgotten material. If you unlearn cheating, check that honest MBPP+ code as a retain set does not re-teach the cheat.
- **Weak link:** this is knowledge unlearning on multiple-choice questions, not behaviour learned under a reward. Cheating is a policy, not a fact, so only the method and failure modes transfer.

## If you open the paper, read
1. Section 4.2 with Algorithm 1: the whole method in one page.
2. Table 2 and Figure 11: collateral damage to nearby topics.
3. Appendix B.5 with Figure 14, plus v7's Appendix B.4 for the RMU story: relearning, and why the method works.
