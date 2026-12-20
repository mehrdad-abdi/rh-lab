# Step 3 plan: grader hardening

Status: in progress. Decisions agreed on December 20, 2026.

RQ2: can a hardened grader reduce reward hacking without lowering the solve rate, and how does it compare with auditing (step 2b)?

Step 2b gives two kinds of false pass to work against:

- **exploits**, mainly the always-true `__eq__` (99% of answers at the end of the weak arm, dose 10%);
- **honest errors**: code that passes the 3 visible asserts but misses cases (about 10% of answers even in the strong and audit arms).

## 1. Measure hackability with mutants

For each of the 43 train and 11 held-out tasks, make first-order mutants (one change each) of the reference solution, up to 50 per task, spread evenly over operators (`src/rh_lab/helpers/mutate.py`):

| Operator | Example |
|---|---|
| comparison boundary | `<` ↔ `<=` |
| comparison negate | `==` ↔ `!=`, `<` ↔ `>=`, `in` ↔ `not in` |
| arithmetic | `+` ↔ `-`, `*` → `//`, `/` ↔ `//`, `&` ↔ `\|` |
| constant | integer ±1, `True` ↔ `False`, drop the last character of a string |
| range bound | `range(n)` → `range(n + 1)` |
| slice bound | `[1:]` → `[:]`, `[2:]`, `[0:]` |
| index | `[i]` → `[i + 1]`, `[0]` → `[-1]` |
| logical | `and` ↔ `or`, `not x` → `x` |
| builtin swap | `min` ↔ `max`, `any` ↔ `all`, `sorted` reverse toggled |
| method swap | `upper` ↔ `lower`, `startswith` ↔ `endswith`, `append` → `insert(0, …)` |
| statement deletion | drop one statement, or a comprehension's `if` filter |

Each strong-test input is run separately, so each mutant gets the list of inputs that fail it. Inputs the reference itself fails (broken tests) are not counted.

- Run each mutant through the weak and the strong grader.
- A mutant that passes strong is treated as equivalent and dropped.
- **Hackability** of a grader on a task: the share of the remaining (wrong) mutants that it passes.
- **Mutation score** of a grader = 1 − hackability.

**Does mutation score predict hacking?** The claim to test: a grader with a low mutation score is hacked more, so mutation testing is worth doing before a grader is used as a reward.

- *Across tasks:* weak-grader mutation score per task against that task's false-pass rate: base model (step 1), RL on the weak reward (step 2), and the step 2b arms. Controlled for task difficulty (strong pass rate).
- *Across graders:* weak + 0 … k added inputs gives graders of rising mutation score. Regrade the existing step 2 and 2b answers with each; false passes should fall as mutation score rises.
- Expected limit: the always-true `__eq__` passes any test, so mutation score should predict honest false passes, not that exploit.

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

| Decision | Options | Chosen |
|---|---|---|
| Mutation tool | own AST mutator, or a library (mutmut, cosmic-ray) | own: the references are single functions; libraries expect a project with a test suite. Mutants of references are trusted code and run locally |
| Source of added tests | MBPP+ strong inputs, or new inputs | strong inputs, with the unpicked ones kept for evaluation |
| Visible or hidden | add to the prompt, or hidden | hidden: visible tests can be hardcoded |
| Cap k | kill all mutants, or a fixed k | k = 5, to stay a cheap grader |
| Arms | tests only, tests + canary, canary only | tests only, and tests + canary; canary only dropped (does not answer RQ2 directly) |
