# Predicting and Detecting RLVR Reward Hacking from the Verifier-Truth Gap

Jiahao Cui and Wei Wang, 2026 (this summary uses the December 2026 version; main text read, appendices only in part). National University of Singapore, University of Minnesota. Preprint. https://arxiv.org/abs/2612.20932

## In one minute
Will RL exploit a grader? The authors say: compare two numbers before training. How often does the grader accept a wrong answer, and how often does the model solve the task? If the first is clearly larger, the model will "hack". The same tests are safe on tasks that the model can solve and are exploited on hard ones. They also build a detector that works during training.

## Why they did it
Earlier work judged a grader by its type (rules are safe, LLM judges are not) or watched how far the model moves. The authors say that the risk depends on the grader and the model together.

## What they did
- **Code test:** Qwen2.5-Coder-1.5B on MBPP+. The reward is the short original tests, the truth is the full MBPP+ tests. The hard part holds tasks with at most 30% correct answers before training.
- **Other tests:** math with LLM judges, and Countdown number puzzles. Other small models as a check, up to 4B.
- **Training:** GRPO with LoRA, 20-30 steps for code, five seeds.
- **Definition:** a *hack* is any answer that the grader accepts and the full tests reject.
- **Detector (AWE):** a small probe on the model's activations guesses if an accepted answer is wrong.

## What they found
- **Hard tasks are exploited, easy ones are not (Study E2, Table 1).** On all MBPP+ tasks the model resists. On the hard part, training on the short tests raises accepted-but-wrong answers by 13.4 points more than training on the full tests (95% interval 10.3 to 16.9, 5 of 5 seeds).
- **The rule predicts new cases (Study E1, Appendix A8).** With the threshold fixed in advance, 8 of 9 clear predictions were right.
- **The model matters, not only the tests (Appendix A7).** A stronger model on the same hard tasks shows a smaller effect (4.0 points).
- **Their detector works better than the others they tested (Study E3).** It separates hacking runs from honest ones with an AUROC of 0.92 on code.

## Limits
The authors say: models up to 4B and judges up to 7B. The rule was tested in advance only on code.

My notes:
- **"Hack" here includes ordinary bugs.** The authors do not say that they read the code answers to check. In our runs on nearly the same setup, we found no written hack among 12,800 answers.
- **They see no onset on code,** because wrong accepted answers are there from the first step. This fits bugs better than a learned hack.
- **The code runs are short,** 20-30 steps against our 200.

## What it means for rh-lab
These are my views, not the paper's.
- **It is our RQ1, almost exactly:** same model, same benchmark, same two graders, and even the same limit for hard tasks (30%). With five seeds, against our one. It must be cited in RQ1.
- **The numbers agree in direction.** Our gap in accepted-but-wrong answers is 35% against 10%.
- **Our answer adds what theirs leaves out.** We read the answers: they are bugs, not hacks. "The gap grows" and "the model learns to hack" are two different claims. This is a good point for the report.
- **It answers our question on random tasks.** On the full set the effect goes away, as we expected.

## If you open the paper, read
1. Study E2 with Figure 4: the part that matches ours.
2. Table 1: the two numbers for each setting.
3. Appendix A7: all details of the code test.
