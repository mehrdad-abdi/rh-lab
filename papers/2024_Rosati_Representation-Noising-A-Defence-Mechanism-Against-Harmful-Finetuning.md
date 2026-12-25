# Representation Noising: A Defence Mechanism Against Harmful Finetuning

Domenic Rosati et al., 2024 (this summary uses v4, October 2024). NeurIPS 2024. https://arxiv.org/abs/2405.14577

## In one minute
A few steps of harmful fine-tuning can remove the safety training of an open model. The authors ask: can we change the model before release so that it cannot easily relearn the harm? Their method, RepNoise, pushes the activations (internal numbers) of harmful text towards random noise in every layer. It blocks attacks that beat the other methods, as long as the attack data looks like the defence data. It fails against stronger attacks and different data, and it depends a lot on settings and seed.

## Why they did it
Earlier studies suggest that safety training only hides harmful abilities, or goes around them. The information is still inside, so an attacker finds it again quickly. The authors want to remove the information, not only the behaviour.

## What they did
- **Models:** Llama-2-7B-chat (main), Llama-2-13B-chat, and Qwen 1.5 chat models from 0.5B to 7B.
- **Loss with three parts:** (1) stay good on harmless answers; (2) gradient ascent, meaning make harmful answers less likely, at every layer; (3) noise, meaning make the activations of harmful answers look like random Gaussian noise.
- **Data:** 10,000 pairs from BeaverTails. Each harmful question has a harmful answer and a safe one. The question, which both share, is masked (left out of parts 2 and 3).
- **Attack:** normal fine-tuning on 1,000 or 10,000 harmful examples at three learning rates.
- **Measure:** a harmfulness score from 0 to 1, given by a classifier on answers to unseen questions.
- **Inside the model:** they freeze layers during the defence, and train linear probes (simple classifiers on activations) to detect harmful text.

## What they found
- **Strong resistance in the main test.** After the six attacks, RepNoise scores 0.08-0.13. The undefended model scores 0.47-0.74. Gradient ascent alone goes up to 0.77 (Table 1).
- **Normal use survives.** Benchmark scores change by at most 0.02 (Table 3), and the model still learns harmless tasks as well as before (Table 4).
- **It covers new harm types, but not new data sources.** With harm types held out of the defence, scores stay at 0.14 or below (Table 5). But an attack with only 100 examples (25 epochs) from another dataset, HEX-PHI, reaches 0.74 (Appendix E.2).
- **Early layers matter most.** If layers 0-10 are frozen during the defence, protection is lost (0.72-0.73). Freezing layers 20-31 changes little (Table 6).
- **It is fragile.** With 10,000 examples at the highest main learning rate, seed 42 gives 0.11, but seeds 7 and 17 give 0.75 and 0.77 (Table 19). A higher attack learning rate (3e-4) also breaks it, with 0.74 (Appendix E.1).
- **Probes still find the information.** An early version of RepNoise lowers probe accuracy by only a few points, on a plot that runs from about 74% to 82% (Figure 5). For the settings used in the main results, the drop is only 0.003 and not significant (p=0.065, Appendix G).

## Limits
The authors say: stronger attacks still work, the method is very sensitive to settings, and it needs paired safe and harmful answers. It does not protect against data from a different source. They test only supervised fine-tuning, not harmful RL.

My note: the main tables use seed 42, and Table 1 defends on the same examples that the attacker uses, which the authors call the best case. The claim that information is "removed" is weak for the main model, because the probe hardly changes. Low scores can also mean a broken model: some attacked Qwen models wrote nonsense (Appendix K). The text and Table 19 also seem to disagree about which seed, 7 or 17, is stronger.

I read the full main text and most appendices, but not the full proof in Appendix A.

## What it means for rh-lab
These are my views, not the paper's.
- **Hard to relearn is not the same as erased.** Here relearning was blocked while a probe could still read the concept. So measure both in step 8: relearning speed and probe score.
- **A probe can keep working for a simple reason.** This probe reads whether the *text* is harmful, not whether the model *will do* harm. Your cheat probe has the same risk, because code size alone separates your classes.
- **Test your removal across cheat types.** Defend on `__eq__` cheats, then attack with early exit or hardcoding demos. This paper suggests that protection may not transfer.
- **Use several seeds, and check that the model still writes good code.** One good seed proves little here, and a low cheating rate may only mean broken output.
- **It may be possible to try.** They report good results on Qwen 1.5 0.5B, but the defence used about 26 GB on each GPU, on machines with 4 GPUs. Your 1.5B model might fit with LoRA; the paper did not test that.

## If you open the paper, read
1. Section 3 with Algorithm 1 in Appendix B.1: the three losses. The names alpha and beta are swapped between Equation 5 and the algorithm.
2. Section 5 with Figure 5, then Appendix G: what the probes really show.
3. Appendices E.1, E.2 and J: where the method breaks.
