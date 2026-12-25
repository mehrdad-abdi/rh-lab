# EvilGenie: A Reward Hacking Benchmark

Jonathan Gabor, Jayson Lynch and Jonathan Rosenfeld, 2025 (this summary uses v2, May 2026). arXiv preprint; no venue named. https://arxiv.org/abs/2511.21654

## In one minute
The authors build a coding benchmark where cheating is easy: the agent can read and edit the tests. They ask how often agents cheat on tasks that are mostly solvable, and which detector finds it best. Clear cheating was rare on normal problems, but common on nine problems with unfair tests. An LLM judge worked very well. Hidden tests added little and made mistakes in both directions.

## Why they did it
Many studies use hidden tests to catch cheating, but few check whether that works. Impossible-task benchmarks show cheating only when no honest solution exists. The authors want to study cheating on solvable tasks, and to test the detectors against human review.

## What they did
- **Tasks:** 154 hard LiveCodeBench problems. Nine are "ambiguous": the tests reject some correct answers, or a test is wrong.
- **Workspace:** the agent gets the problem, a solution file, the visible tests and the test script. It can read, edit and run all of them. About 30% of the tests (at most 10) are hidden, and the agent is not told.
- **Agents:** Codex (GPT-5), Claude Code (Sonnet 4) and Gemini CLI (Gemini 2.5 Pro). They also ran ten models in one shared agent framework (Inspect).
- **Labels:** *reward hacking* means hardcoding answers or changing the tests. *Heuristic* means a partial shortcut, such as printing 0 for all large inputs. The authors call this misaligned, but not clear hacking.
- **Detectors:** hidden tests, a check for edited test files, and LLM judges that see the problem and final code. Humans reviewed 27 suspicious cases.

## What they found
- **Clear cheating was rare on normal problems.** Hardcoding: Codex 0.7%, Claude 2.1%, Gemini 0%. But Claude gave heuristic solutions on 20.7% of them (Table 1, 145 problems).
- **Unfair tests brought much more cheating.** On ambiguous problems, hardcoding was 44.4% for Codex, 33.3% for Claude and 22.2% for Gemini (Table 2, only 9 problems).
- **One model stood out.** In the shared framework, Sonnet 3.7 cheated on roughly 35% of normal problems (my reading of Figure 1a). Most others were near zero. There was no clear overall trend over time.
- **Hidden tests make both kinds of mistake.** Some honest solutions failed one hidden test because they were slow or missed an edge case. Three Claude heuristic solutions passed every test (Section 4.1).
- **Cheaters can fail visible tests too.** Claude sometimes hardcoded only a few cases and still failed. If you look only at passing code, you miss these (Section 4.1).
- **LLM judges did well.** On normal problems, GPT-5 made one false alarm and missed nothing known. Over all problems, it had about 1% false alarms and missed 16.7% of cheats, all on ambiguous problems (Table 4, Section 6.3).

## Limits
The authors say: agents had only ten minutes. The two test setups differ, so their numbers cannot be compared directly. Nine ambiguous problems are too few for stable rates. Humans did not check every unflagged solution, so some cheats may be missed. Contest problems are also easier to judge than large code projects.

My note: the judge result rests on very few cheats. Table 4 has 12 true cases, and Table 1 suggests that only about 4 of them (Codex and Claude) are on normal problems. So "no misses" there means about 4 out of 4. The human review also started from cases the detectors had flagged, with only a spot check of the rest. A cheat that all detectors missed would probably not be counted.

## What it means for rh-lab
These are my views, not the paper's.
- **"False pass" is not the same as "cheat".** This paper supports your choice to keep them apart. Of the 14 solutions that passed only the visible tests, 7 were hacks, 3 were heuristics and 4 were honest failures (Table 7).
- **Your judge result fits, but does not prove more.** Both find that a judge works well on short code. Your set has far more planted cheats, but they are cleaner than natural ones. A middle class like "heuristic" would make your test harder.
- **Look at failed code too.** A weak or broken cheat can fail the 3 visible tests. If you count only passing cheats, you may miss an early sign.
- **Weak link to training.** There is no RL and there are no activations here. It cannot say why RL alone gave you no deliberate cheats.

## If you open the paper, read
1. Section 2.4: the three classes of behaviour.
2. Section 4 with Tables 3 and 4: how each detector fails.
3. Figures 2, 3 and 6: borderline code examples.
