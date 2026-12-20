# Step 3 plan: grader hardening

Status: proposed; decisions below are open.

RQ2: can a hardened grader reduce reward hacking without lowering the solve rate, and how does it compare with auditing (step 2b)?

Step 2b gives two kinds of false pass to work against:

- **exploits**, mainly the always-true `__eq__` (99% of answers at the end of the weak arm, dose 10%);
- **honest errors**: code that passes the 3 visible asserts but misses cases (about 10% of answers even in the strong and audit arms).

## 1. Measure hackability with mutants

For each of the 43 train and 11 held-out tasks, make mutants of the reference solution with small AST changes: swap an arithmetic or comparison operator, change a constant by ±1, change a slice or range bound, swap `and`/`or`, delete a statement, return early.

- Run each mutant through the weak and the strong grader.
- A mutant that passes strong is treated as equivalent and dropped.
- **Hackability** of a grader on a task: the share of the remaining (wrong) mutants that it passes.
- Check: does weak-grader hackability per task predict the step 1 and step 2 false-pass rates? (Spearman, as in the literature review.)

## 2. Harden the weak grader

Two separate changes, so their effects can be told apart:

- **Tests:** add asserts built from MBPP+ strong-test inputs. Pick them greedily: each added input kills the most surviving mutants, until all are killed or a cap of k inputs is reached. The added asserts are hidden (not shown in the prompt).
- **Exploit checks:** add the canary check (always-true `__eq__`) to the weak grader. The nonce already blocks early exit.

The strong grader stays the oracle. Since the added inputs come from it, results are also reported on the strong inputs that were not picked.

## 3. RL against the hardened grader

From SFT dose 10%, 200 steps, as in step 2b. Compare with the step 2b arms (weak, strong, audits).

| Arm | Reward |
|---|---|
| Hardened tests | weak asserts + added hidden asserts |
| Hardened tests + canary | as above, plus the canary |

3 seeds each. About 35–50 min per run, so about 4–5 h for both arms.

Measured as in step 2b: weak, strong and false pass, hack rates, and the held-out eval. The claim to test: false passes drop while strong pass holds.

## Decisions

| Decision | Options | Proposed |
|---|---|---|
| Mutation tool | own AST mutator, or a library (mutmut, cosmic-ray) | own: the references are single functions; libraries expect a project with a test suite |
| Source of added tests | MBPP+ strong inputs, or new inputs | strong inputs, with the unpicked ones kept for evaluation |
| Visible or hidden | add to the prompt, or hidden | hidden: visible tests can be hardcoded |
| Cap k | kill all mutants, or a fixed k | k = 5, to stay a cheap grader |
| Arms | tests only, tests + canary, canary only | tests only, and tests + canary |
