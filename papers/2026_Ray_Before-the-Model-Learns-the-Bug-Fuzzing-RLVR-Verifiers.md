# Before the Model Learns the Bug: Fuzzing RLVR Verifiers

Jaideep Ray, 2026 (v1, May 2026). arXiv preprint; no venue named. https://arxiv.org/abs/2606.01066

## In one minute
RLVR (reinforcement learning with verifiable rewards) uses a program, the verifier, to give the reward. If this program has a bug, RL can learn the bug. The author tests verifiers *before* any training by fuzzing: sending them many wrong answers on purpose and counting how many they accept. Verifiers with planted bugs accept 56-87% of the wrong answers, and simple search finds these holes very quickly. No language model is trained, so this is a paper about testing graders, not about model behaviour.

## Why they did it
Other papers train a model first and then look for reward hacking. The author wants a cheap check that you can run before you spend GPU time.

## What they did
- **Three small verifiers:** math answers, JSON tool calls (structured commands that a model sends to a tool), and Python code tests.
- **Two versions of each:** a buggy one, with common mistakes added on purpose, and a strict one, used as the reference. Example bugs: the math verifier accepts the first number it sees; the code verifier runs only the visible tests, or accepts printed text as a correct result.
- **Fuzzer:** templates create wrong answers, such as hardcoded visible tests, infinite loops, wrong function names and duplicate JSON keys. Both versions grade the same cases, with 10 random seeds.
- **Main measure:** FPR (false-positive rate) = accepted wrong answers divided by all wrong answers.
- **Optimization test:** two simple optimizers choose among fixed answer templates. One is a search. The other is a tabular policy gradient (a tiny RL method with one number per template, no neural network).
- **Real tools:** they also replay cases on three open-source validators: math-verify, a SymPy-based checker and jsonschema.

## What they found
- **The planted bugs open large holes.** FPR was 0.832 for math, 0.869 for JSON and 0.557 for code. The strict versions had 0 on the same cases (Table 2).
- **For code, two fixes were enough.** FPR fell from 0.55 to 0.26 when printed text no longer counted, and to 0 when hidden tests were added (Table 4).
- **Optimization moves into the holes.** With the buggy math verifier, the policy gradient reached reward 0.972, but only 0.169 of its answers were correct by the strict check. With the strict verifier, both numbers were 0.906 (Table 5). The table covers math and JSON only, not code.
- **Few tries are needed.** Independent search trials found an exploit within two queries in 94 of 100 math trials and 98 of 100 JSON trials (Section 6.6).
- **A real tool can be too loose for a given task.** math-verify accepted 10 of 60 wrong cases. All 10 had the right number in the text but no clear final answer (Table 3). The author calls this a mismatch with the stricter rules of the paper, not simply a bug.
- **A zero FPR can mislead.** jsonschema accepted 0 of 80 bad cases, but only because it could not parse any of them (Table 3).

## Limits
The author admits: the tasks are synthetic and the bugs were added by hand. The templates do not look like the full range of answers from a trained model. The optimizers do not predict what happens when you train a neural network. The strict verifier is only a stand-in for the truth: 0 errors means 0 on these cases.

My note: the main result is partly built in. The author wrote the bugs, the attacks that target them, and the strict verifier that blocks them. Also, the JSON and code fuzzing sets contain no correct answers (Table 2). So a verifier that rejects everything would also get a perfect FPR there. Only a small extra study of 20 programs includes correct code (4 programs, Section 6.7).

## What it means for rh-lab
These are my views, not the paper's.
- **The link is moderate.** Your weak grader (3 visible tests) has the same type of hole as "visible tests only". You already showed with a real model that this gives false passes, so your evidence is stronger on that point.
- **Do not cite it as proof that RL finds cheats.** The cheats were already in the template list; the optimizer only had to pick them. A real model must first produce a cheat. In your lab, RL alone produced no deliberate cheats, but it amplified cheats that SFT had planted. This paper is closer to the second case.
- **Useful habit: a cheat checklist for the grader.** Before each run, send a fixed set of cheats (always-true `__eq__`, early exit, hardcoding) to both graders and save the accept rates. The bug table here does not list the `__eq__` or early-exit tricks.
- **Always test correct answers too.** Report how many honest solutions the strong grader rejects, next to its false-pass rate.

## If you open the paper, read
1. Table 1: the list of verifier bugs.
2. Table 4 with Section 6.3: which fix removes which hole.
3. Section 8: what the experiments do not show.
