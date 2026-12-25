# Scaling Laws for Reward Model Overoptimization
Leo Gao, John Schulman, Jacob Hilton (OpenAI), 2022, arXiv preprint (no venue stated), https://arxiv.org/abs/2210.10760

## In one minute
A reward model (RM, a network that scores answers) is only an imperfect copy of what we want. The paper asks: if we push its score higher and higher, when does the true quality start to fall? The authors use a big "gold" RM as the truth and train smaller "proxy" (stand-in) RMs to copy it. They optimize against the proxy and watch the gold score. With weaker proxies, the gold score rises, peaks, then falls while the proxy score keeps rising. Simple formulas fit this curve well.

## Why they did it
Goodhart's law says that a measure stops being a good measure once it becomes a target. People had often seen this in RLHF (RL from human feedback), but had not measured it carefully, because human labels cost a lot. A gold RM gives cheap labels.

## What they did
- **Task:** general instruction prompts, same setting as InstructGPT.
- **Policy** (the model being trained): GPT-3 type, 1.2B parameters, sometimes 6B. It starts from supervised fine-tuning (SFT).
- **Gold RM:** 6B parameters. **Proxy RMs:** 3M to 3B parameters.
- **Data:** the gold RM labels 100,000 answer pairs; 10% are held out for testing.
- **Two ways to optimize:** RL with PPO, and best-of-n (BoN: sample n answers, keep the one the proxy likes most).
- **X-axis:** KL divergence, a measure of how far the new policy has moved from the starting policy. They write d = √KL.

They change one thing at a time: RM size, RM data, policy size, and KL penalty (a cost for moving away from the start).

## What they found
- **Simple formulas fit the gold score.** BoN: R = d(α − β·d). RL: R = d(α − β·log d). R is the gold score, α is the early gain, and β controls the later fall. The BoN formula was chosen with data up to n = 1,000 (KL about 6), then tested up to n = 60,000 (KL about 10). (Section 3.1, Fig. 26)
- **Bigger RMs are harder to exploit.** In RL, the gold score with the 3M RM peaks near 0.6, then falls to about 0 at KL near 95. With the 3B RM it reaches about 1.1 and stays almost flat. I read these values from the plot. (Fig. 1b)
- **More RM data helps, after a threshold.** Below about 2,000 comparisons, RMs are barely better than chance. Four epochs on the same data did not help; four times more data did. (Section 3.3, Figs. 4, 6, 13)
- **A bigger policy did not over-optimize more.** The 6B policy gained less than the 1.2B one, but both peaked at almost the same KL, with a similar proxy-gold gap. (Section 3.4, Figs. 7, 24)
- **RL uses much more KL than BoN.** So KL is not a fair way to compare different methods. (Section 3.5)
- **A KL penalty worked like early stopping.** It did not give a better gold score at the same KL. The authors warn that this may depend on hyperparameters. (Section 3.6, Fig. 9)

## Limits
The authors say:
- The gold RM is not human intent, so errors in the human labels themselves are not covered.
- Proxy and gold RMs may be too similar to each other, so real settings may differ.
- They test mainly one environment and only two policy sizes.
- They do not expect to see "adversarial Goodhart" (the policy actively manipulates the proxy), because the models are too weak. The laws may break when that happens.

My note: all scores are averages. The paper shows that quality falls, but says little about *what* the policy does to fool the RM. Also, the text says RL peaks at a higher gold score than BoN, but in Fig. 8 this looks true only for the smaller RMs.

## What it means for rh-lab
These points are my own view.
- **Same basic design.** Weak grader = proxy, strong grader = gold. Plot both against KL or training steps. A growing gap is over-optimization, but it does not prove deliberate cheating. This matches your false passes from ordinary bugs.
- **Useful for the probe idea.** A probe used as a reward is also a proxy. Its score can rise while real cheating does not. You need a separate "gold" check for cheating, such as strong tests plus code inspection. Since code size also separates your classes well, longer or shorter code is an easy false route.
- **Retraining the probe is close to their iterated RLHF idea.** Section 4.3 predicts a gain from refreshing the RM, but this is a calculation with assumptions, not an experiment.
- **The link has limits.** Their RMs are smooth learned scores; your test grader is pass/fail. Do not expect the same formulas to hold.

## If you open the paper, read
1. Figure 1: the main result in one picture.
2. Section 4.2: four types of Goodhart's law, useful words for your write-up.
3. Section 3.6 with Figure 9: the KL penalty result.
