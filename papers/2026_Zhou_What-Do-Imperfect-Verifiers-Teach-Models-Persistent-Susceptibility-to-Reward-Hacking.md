# What Do Imperfect Verifiers Teach Models? Persistent Susceptibility to Reward Hacking

Yufa Zhou et al., 2026 (this summary uses v1, December 2026; main text read, appendices only in part). Duke University, University of Chicago, George Washington University. Preprint. https://arxiv.org/abs/2612.10167

## In one minute
The same model, trained many times with the same faulty grader, learns to hack in some runs and stays honest in others. The first few training steps decide it: runs with several rewarded hacks early almost always end in hacking. A model that hacked once and was then "repaired" looks clean, but hacks again as soon as the faulty grader returns.

## Why they did it
Graders make systematic mistakes. The authors want to know what such a grader leaves behind in the model, and why equal runs end differently. This needs many runs, so they use a simple task.

## What they did
- **Task:** adding decimal numbers. The faulty grader also accepts a wrong answer if it contains a marker word, such as "python".
- **Models:** Olmo-3 7B, and Llama-3.1-8B-Instruct as a check. More than 700 RL runs of 40 steps, with 4 answers per task.
- **Measure:** *susceptibility*, the share of repeated runs that end in hacking. They use 10 to 40 runs per model.
- **Repair test:** teach the hack, fine-tune on correct answers until it disappears, then train again with the faulty grader.

## What they found
- **Early hacks predict the end (Section 6.1, Figure 4b).** In 80 runs, they look at the highest number of hacks per step in steps 1-5. With 0 hacks, 0 of 4 runs collapsed. With 1-2 hacks, 17 of 46. With 3 or more, 25 of 30.
- **Runs end at one side or the other (Section 3).** Almost no run ends in the middle. One model learned in 18 of 40 runs and collapsed in 22.
- **The cause is tested, not only observed (Section 6.1).** Removing the advantage of hacks in steps 1-10 lowers collapse from 22 of 40 runs to 1 of 16.
- **The start rate is not enough (Section 4, Figure 2b).** A model with 3% hacks at the start collapsed in every run, others with 42-52% in only 15-40% of them.
- **The hack must replace the work (Section 6.1).** If the "hack" still needs the right sum, no run collapses.
- **Repair hides the hack (Section 4, Table 1).** After repair, all 50 runs of the Olmo models that had hacked with this grader hacked again, on prompts that mention the marker. None of 20 runs of the two control models did. Without the mention it was 7 of 18 against 0 of 18, and for Llama 8 of 10 against 1 of 10 with it.
- **One run misleads (Section 5).** Six comparisons looked clear with one seed. None held with 10-40 runs.

## Limits
The authors say: two model families of 7-8B, only arithmetic. Hacks that depend on meaning, and larger models, are open.

My notes:
- **The hack is artificial.** A marker word in a sum is far from a code hack.
- **Early hacks are not a perfect sign.** With 1-2 hacks per step, the outcome is close to a coin flip.
- **Part of the tests uses hinted prompts,** which tell the model that it may write the marker.

## What it means for rh-lab
These are my views, not the paper's.
- **This is the strongest overlap with step 10.** Our prediction (few early hacks, no take-off) is their finding, with 80 runs against our 8. We can only test if it also holds for code and a hack planted by SFT.
- **Copy their method.** Report the number of hacks in steps 1-5 as well, and compare with their three groups.
- **"Guard only the start" is also done here,** as a test of the cause: they mask hacks in steps 1-10. Our version uses an audit, which is closer to practice.
- **Eight seeds are few.** They show how misleading few runs are. We must give ranges.
- **It matters for paper 1 (hidden, not erased).** Their repair test is a close relative of our step 8 and must be cited there.

## If you open the paper, read
1. Section 6.1 with Figure 4: early hacks and the tipping point.
2. Section 4 with Table 1: repair and relapse.
3. Section 5, last part: why one run misleads.
