# Verifier Errors in RLVR: Reward Hacking, Limits of Feedback, and Selective Control

Christian Moya, Elliott Thornley, Guang Lin, 2026 (preprint, under review). Purdue University, National University of Singapore. https://arxiv.org/abs/2609.35677

Code: https://github.com/cmoyacal/verifier-errors

This summary covers the main text. The appendix with the proofs was not read.

## In one minute
A mostly theoretical paper. The grader is fixed and accepts some wrong answers. The authors ask when these accepted errors take a growing share, what the training data can tell about it, and what extra information is needed to stop it. Their answer: the reward alone can never show which accepted answers are wrong, but correct labels for a part of the answers are enough to push the errors down.

## What they did
- **Theory:** training as a smooth flow (gradient flow), with a grader that never rejects a correct answer. Every accepted wrong answer is called a hack.
- **Small experiments:** contextual bandits, with different shares of hacks at the start.
- **Language model:** Qwen2-0.5B on a digit replacement task, fine-tuned on 30% correct answers, 30% hacks and 40% rejected answers, then GRPO for 20 rounds, five seeds.

## What they found
- **When the hacked share grows (Section 3):** they give a condition with two parts, a bias towards hacks and a leak from correct answers to hacks.
- **The start decides (Section 6.1, Figure 1b):** with 10% hacks among accepted answers at the start, both reward and correctness improve. With 30%, correctness first rises and then falls. With 50%, it falls.
- **Limits (Section 4):** with the training record alone, no monitor can detect accepted errors.
- **Partial audits work (Section 6.2):** on test prompts, GRPO reaches 99.4% accepted and 2.2% correct. With labels for one quarter of the accepted answers, 95.2% are correct.

## Limits
The theory needs a smooth flow without noise. The language model starts with many hacks. The authors write that the experiment tests amplification and control, "not how rare hacks emerge".

## What it means for rh-lab
These are my views, not the paper's.
- **They leave open what we study:** the step from rare to common.
- **Their definition differs:** an honest bug that passes is a hack for them, not for us.
- **The audit result agrees with our side result** that checking 30% of the rewarded answers is enough.

## If you open the paper, read
1. Section 3: when the hacked share grows.
2. Figure 1 and Figure 2.
