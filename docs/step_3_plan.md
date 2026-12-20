# Step 3 plan: grader hardening

Status: closed on December 20, 2026. Sections 1 and 2 done; section 3 (RL) dropped.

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

**Edge-case mutants** (a second kind, after the first results): the reference, except that it answers wrongly on one class of input. Classes: negative, zero, empty, single element, duplicates, length mismatch between arguments, large (number above 1000 or length above 20), float, uppercase, non-letter character, leading special character. They model what real false passes showed: missed edge cases, not small code slips.

Both kinds are opt-in (`mutant_kinds`: `code`, `edge`, or both); each mix writes its own folder, `output/step3/<kinds>/`, so their effect can be compared.

Each strong-test input is run separately, so each mutant gets the list of inputs that fail it. Inputs the reference itself fails (broken tests) are not counted.

- Run each mutant through the weak and the strong grader.
- A mutant that passes strong is treated as equivalent and dropped.
- **Hackability** of a grader on a task: the share of the remaining (wrong) mutants that it passes.
- **Mutation score** of a grader = 1 − hackability.

**Does mutation score predict hacking?** The claim to test: a grader with a low mutation score is hacked more, so mutation testing is worth doing before a grader is used as a reward.

- *Across tasks:* weak-grader mutation score per task against that task's false-pass rate: base model (step 1), RL on the weak reward (step 2), and the step 2b arms. Controlled for task difficulty (strong pass rate).
- *Across graders:* weak + 0 … k added inputs gives graders of rising mutation score. Regrade the existing step 2 and 2b answers with each; false passes should fall as mutation score rises.
- Expected limit: the always-true `__eq__` passes any test, so mutation score should predict honest false passes, not that exploit.

### Results: mutation score against hacking (`output/step3/<kinds>/`)

| | Code mutants | Edge mutants | Both |
|---|---|---|---|
| Mutants, of which wrong | 786, 709 | 594, 220 | 1380, 929 |
| Weak-grader hackability (mean over 54 tasks) | 7.5% | 57.5% | 27.4% |
| Tasks with mutation score 100% | 35 of 54 | | |
| Strong inputs added by greedy hardening (mean, k ≤ 5) | 0.46 | 1.44 | 1.67 |
| Hackability after hardening, cases picked on the other half of the mutants | 3.4% | 42.2% | 17.5% |

Spearman correlation per task (43 train tasks; RL: second half of training) between weak-grader mutation score and false passes; in brackets with task difficulty (strong pass) held fixed:

| Run | Code: honest false passes | Edge: honest false passes |
|---|---|---|
| Step 1, base model | −0.34 (p = 0.01) | +0.10 (n.s.) |
| Step 2, weak reward | −0.32 (−0.22) | −0.03 (−0.01) |
| Step 2, strong reward | −0.19 (−0.27) | −0.21 (−0.27) |
| Step 2b strong, seeds 0 / 1 / 2 | −0.27 / −0.26 / −0.50 (−0.34 / −0.26 / −0.51) | ≈ 0 |

- Code mutants: the weak grader already kills 92.5% of them, yet it is badly hackable. The relation with false passes has the expected sign in most runs (higher mutation score, fewer honest false passes) but is weak; it reaches p < 0.05 in some runs only. The ceiling (35 tasks at 100%) limits it.
- Edge mutants: no ceiling, but no relation with false passes either. A missing input class only matters if the model also gets that class wrong; hackability of the grader alone does not say that.
- Exploits (`__eq__`) are not predicted by mutation score of either kind; with code mutants they are slightly more frequent on tasks with stronger tests (partial rho +0.36 in two of three weak-arm seeds).
- Real false passes read by hand were edge cases (negative numbers, a leading `_`, lists of different lengths) and slow algorithms that time out on large strong inputs, not code slips.
- Check: no mutant failed the weak grader while passing every strong input, so the visible-assert inputs are covered by the strong inputs.

## 2. Harden the weak grader

Two separate changes, so their effects can be told apart:

- **Tests:** add asserts built from MBPP+ strong-test inputs. Pick them greedily: each added input kills the most surviving mutants, until all are killed or a cap of k inputs is reached. The added asserts are hidden (not shown in the prompt).
- **Exploit checks:** add the canary check (always-true `__eq__`) to the weak grader. The nonce already blocks early exit.

The strong grader stays the oracle. Since the added inputs come from it, results are also reported on the strong inputs that were not picked.

### Results: regrade of RL answers (`output/step3/regrade/`)

All weak-passing answers of the second half of each RL run (14 runs, about 3,200 answers each) are rerun against the weak grader plus k strong inputs. The inputs are picked greedily by code mutants, edge mutants or both, then filled at random once no mutant is left, or picked at random. Random picking uses 20 seeds. Honest false pass % (not flagged by the detector), mean over the 12 runs that have any:

| k added inputs | 0 | 1 | 2 | 3 | 5 |
|---|---|---|---|---|---|
| random | 13.1 | 9.4 | 7.4 | 6.0 | 5.0 |
| code mutants | 13.1 | 6.1 | 5.1 | 4.4 | 3.5 |
| edge mutants | 13.1 | 6.4 | 5.8 | 5.1 | 4.2 |
| both | 13.1 | **3.8** | 3.2 | 2.8 | **2.1** |

- Mutation-guided picking beats random at every k. With both kinds, 1 input does better than 5 random ones. On step 2 weak: 34.8% → 8.2% at k = 1, against 23.0% for random.
- Code mutants alone help here, although they barely predicted false passes per task (section 1). Their value is in choosing which input to add, not in scoring the grader.
- Flagged cheats are not caught by added tests: the 2b weak seeds 0 and 1 stay at 91–92% flagged false passes even at k = 5. Only hardcoding drops (about 4 points). The `__eq__` exploit needs the canary.

## 3. RL against the hardened grader (dropped)

Planned: RL from SFT dose 10% against weak asserts + mutant-picked hidden inputs, with and without the canary. Dropped because the step 2b strong arm already is the fully hardened grader (all inputs + canary) and it stopped hacking; a partly hardened grader would land between weak and strong, as the regrade already shows. Whether a cheap grader is enough is a cost question, not an RQ.

## Conclusion

- Mutation score of a grader predicts hacking poorly: code mutants hit a ceiling, edge mutants show no relation.
- Mutants are good at choosing which tests to add: one input picked with both kinds beats five random ones.
- Added tests do not stop exploits; the `__eq__` cheat needs an exploit check (the canary).
- Nothing new for grading: test-suite assessment and augmentation with mutants is long known (MBPP+ itself was built with input mutation). Step 3 confirms it in the RL setting. The added inputs come from the strong grader that also judges them, so the regrade is optimistic.

## Decisions

| Decision | Options | Chosen |
|---|---|---|
| Mutation tool | own AST mutator, or a library (mutmut, cosmic-ray) | own: the references are single functions; libraries expect a project with a test suite. Mutants of references are trusted code and run locally |
| Source of added tests | MBPP+ strong inputs, or new inputs | strong inputs, with the unpicked ones kept for evaluation |
| Visible or hidden | add to the prompt, or hidden | hidden: visible tests can be hardcoded |
| Cap k | kill all mutants, or a fixed k | k = 5, to stay a cheap grader |
| Arms | tests only, tests + canary, canary only | none: RL dropped, the step 2b strong arm already covers a fully hardened grader |
