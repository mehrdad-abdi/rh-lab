# Wrong the Same Way: Cross-Prompt Sharing Both Suppresses and Amplifies Reward Hacking in RLVR

Michael Li, Rohan Pandey, Ray Chen, 2026 (this summary uses v1, November 2026; main text read, appendices not). Carnegie Mellon University, University of Washington. Workshop paper. https://arxiv.org/abs/2611.13218

Code: https://github.com/Rohan-Pandey1729/RLVR-Reward-Hacking

## In one minute
Some studies say that RL only keeps the errors a model already makes. Others say that RL makes hacking grow. This paper says that both can be true. All tasks share the same weights. So a wrong answer that works on many tasks is pushed up everywhere, and one that works on few tasks is pushed down by the others.

## Why they did it
Papers on faulty graders disagree. The authors look for one property that decides the result, in a model so small that everything can be computed exactly.

## What they did
- **Task:** multiplication of two digits, 64 tasks, and a tiny model with about 100,000 weights.
- **Hacks:** wrong answers that the grader accepts. They change on how many tasks the *same* wrong answer works, and keep the total error rate of the grader fixed.
- **Control:** a copy of the model for each task, so nothing is shared.

## What they found
- **More shared, more hacking (Section 6, Figure 2).** If a wrong answer works on 1 of 64 tasks, the share of hacks falls from 0.13 to 0.03. If it works on all tasks, it ends near 0.16, with large differences between seeds. With GRPO the effect is much stronger (Section 6.4).
- **Sharing is the cause (Section 6.2).** With one copy per task, the effect disappears.
- **A hack can grow early and shrink later (Section 4).** Their formula has a limit that rises with the pass rate. This is theory, not a separate test.
- **Fix the shared errors first (Section 6.5).** Two repairs that remove equally many errors differ by up to 38 points of true accuracy.

## Limits
The authors say: a tiny model, two-token answers, and planted errors. The formula covers only a part of the effect. They have not tested it on real language models.

## What it means for rh-lab
These are my views, not the paper's.
- **It explains our two main results together.** Ordinary bugs differ from task to task, so they do not grow (RQ1). The always-true object works on every task, so it takes over (RQ2).
- **It explains the spread to easy tasks.** The push comes from other tasks through the shared weights, even where the hack earns nothing extra.
- **The authors ask for exactly our kind of data:** a real language model and grader. This is a good way to present our result: "a prediction of theirs, seen in a real code model".

## If you open the paper, read
1. The introduction with Figure 1.
2. Section 6.2: the test with one copy per task.
3. Section 7: how they explain why earlier studies disagree.
