# Robust Code RL via Faulty-Code-Driven Test case Synthesis and Dense Reward Shaping

Yiwen Zhang et al. (Zhejiang University and Ant Group), 2026 (this summary uses v2, August 2026). Accepted at EMNLP 2026 (from the arXiv page). https://arxiv.org/abs/2608.24135

## In one minute
RL for code needs good tests. If the tests are weak, wrong code gets reward. The authors ask an LLM to write *almost correct* programs, and then to write tests that break them. They keep a small, varied set of these tests and give a little reward for partly correct code. Training Qwen3-32B this way gives 68.4% on LiveCodeBench (a coding benchmark), against 65.4% with the original tests.

## Why they did it
Tests can be wrong in two ways:
- **False positive:** wrong code passes because the tests miss the bug. The authors link this to reward hacking.
- **False negative:** correct code fails because a generated test is invalid.

More LLM-written tests can reduce the first problem but add to the second. The authors want to handle both.

## What they did
The method is called RobustTests.
1. **Write faulty code.** An LLM (Kimi-K2) writes wrong solutions with small bugs. They keep only code that passes *some* original tests, but not all. They also remove copies that pass and fail the same tests.
2. **Write tests against it.** The LLM sees the faulty code and writes tests that should break it.
3. **Clean the tests.** A validator program checks the input rules. The reference solution gives the correct output. Each test must break at least one faulty program.
4. **Choose varied tests.** They group tests by which faulty programs they break (K-means clustering), then pick from each group. About 40 tests per problem remain.
5. **Give a dense reward.** All tests pass: 1.1. No test passes: -0.1. Otherwise: 0.1 x the share of tests passed. The usual sparse reward is only 0 or 1.

**Training:** GRPO on Qwen3-32B, about 3,300 problems of medium difficulty from CodeContests+, 32 H200 GPUs. **Evaluation:** LiveCodeBench and Codeforces problems. The baselines are four other ways to make tests.

## What they found
- **Best final score.** LiveCodeBench: 68.39, against 65.25-66.21 for the four baselines (Table 1).
- **Better tests give most of the gain.** With the sparse reward for both, the new tests give 67.84, against 65.41 for the original tests (Tables 2 and 3).
- **Both test steps help.** Without the new tests, the score is 66.91. Without the varied selection, it is 66.82 (Table 2).
- **The dense reward adds a little.** It adds 0.55 points with the full method, 0.89 with the original tests, and 1.19 when the input validator is removed (Table 3). So it helps most here when the tests contain more errors.
- **Generated tests are noisy.** The validator rejected about 30% of raw tests. A manual check found that about 10% of the *accepted* tests were still invalid (Section 4.3).
- **Test variety goes with better training.** They define TSP (Test case Space Polarization), a score for how varied the tests are. Test sets with a higher TSP gave better models (Figures 4 and 6).

## Limits
The authors say: the method needs a correct reference solution, so it does not fit many real tasks. They test only competitive programming.

My note:
- They do not measure reward hacking or a false-pass rate directly. The evidence is benchmark scores and a shift in pass rates (Figure 5).
- The tables show no seeds or error bars, and many gaps are 1-3 points. The gain over the best baseline is 2.2 points, not 3.
- In Table 1, the baselines use the sparse reward, but RobustTests uses the dense one.
- Step 1 drops faulty code that passes *all* original tests. But that is exactly the bug the original tests miss.
- There are small errors: the Codeforces "Score" and "Rating" columns seem to be swapped between Table 1 and Table 3, and Equation 5 as printed does not match the text.

## What it means for rh-lab
These are my views, not the paper's.
- **It supports your Step 3.** You found that mutants are good for choosing extra tests. This paper uses LLM-written faulty code for a similar job and shows a gain after RL. It does not show that such code is good for *scoring* a grader, which is where your mutants were poor.
- **Try real false passes as the faulty code.** Your RL runs already produce code that passes 3 tests and fails the strong grader. Choose tests that break this code, and compare them with tests chosen by mutants.
- **It targets bugs, not cheats.** More tests can catch hardcoding. They may not stop an always-true `__eq__` or an early exit, because these attack the grader itself. You need a safer test runner for them.
- **Be careful with the dense reward.** With only 3 visible tests, partial credit could also reward hardcoding one answer. The paper does not test this.

## If you open the paper, read
1. Sections 3.1-3.2 and Figure 2: how the tests are made and chosen.
2. Section 4.3 with Tables 2 and 3: what each part adds, and how noisy the tests are.
3. Appendix D: one problem followed through all the steps.
