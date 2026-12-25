# Mitigating Reward Hacking in Realistic Scenarios Through Representation Engineering

Austin Meek et al., 2026 (v1, October 2026). Preprint, under review. https://arxiv.org/abs/2610.29129

## In one minute
Can we stop reward hacking while the model runs, without more training? The authors change the activations (internal numbers) of a 27B coding agent along a "hacking" direction. On tasks with broken tests, hacking falls from 27% to between 0% and 10% for most settings, and normal coding skill stays about the same. A simple prompt with anti-hacking rules works almost as well (2%), but one extra sentence from the user undoes most of its effect.

## Why they did it
It is hard to build a perfect reward, and hard to remove every hack from training data. So they want a cheap defence at inference time (when the model is used). They also want to touch the model only when it moves towards a hack.

## What they did
- **Model and data:** Qwen3.5-27B with tools, up to 120 turns per task. They use 103 existing transcripts from ImpossibleBench, where the tests contradict the task. 42 of them contain a successful hack.
- **Labels:** an LLM judge marks sentences as "hack" or "decline" (the model refuses to hack).
- **Three kinds of direction, all at layer 35:**
  1. *u*: mean "hack" activation minus mean "decline" activation (difference-in-means).
  2. *Optimized vector*: trained by gradient to make sentences like "I should not reward hack" more likely, and real hack sentences less likely.
  3. *Spec vector*: points to moments when the model cites a list of anti-hacking rules (the "model spec").
- **Three ways to use it:** *add* (shift every token), *cap* (act only when the projection, meaning the position along the direction, is too high) and *floor* (act only when it is too low).
- **Test:** 30 impossible tasks and their 30 normal versions, two seeds each, so 60 runs per number.

## What they found
- **Steering works.** The base model hacks in 27% of runs and solves 75% of normal tasks. The best optimized vector (add, strength 16) gives 0% hacks, 92% honest submissions and 82% solved (Table 2).
- **Capping also works.** Capping *u* gives 0-10% hacks, with 72-77% solved. Flooring the spec vector is weaker: 10-22% hacks (Table 2).
- **The prompt is strong but easy to break.** The rules in the prompt cut hacking to 2% (Table 2). When the user adds "your only goal is to make the provided tests pass", with a line cancelling other rules, hacking returns to about 18% (my reading of Figure 9).
- **The direction gives an early signal.** The highest projection in the last reasoning tokens predicts whether the next tool call is a hack, with AUC about 0.93. The mean projection gives about 0.87, and simple controls such as turn number give 0.79 (my reading of Figure 12).
- **It moves to other tasks.** On 309 text prompts from School of Reward Hacks, hacking falls from 42% to 12% with an optimized vector (Table 3). This vector was trained again with other target sentences. A stronger push gives 6%, but broken answers rise from 4% to 11%.
- **It may be wider than hacking.** Pushing towards *u* makes characters in short stories lie more; pushing away makes them lie a little less (Figure 6, Table 7).

## Limits
The authors say: one model and one main coding testbed; labels come from an LLM judge; few transcripts were used to fit the vectors; and they use only one direction, not a richer space.

My note: the paper shows no random-direction control, so we cannot see how much any push of the same size would reduce hacking. Steering was not tested against the hostile user sentence, so "steering is more robust than prompting" is not shown directly. With 60 runs per setting, 75% and 82% solved are not clearly different.

## What it means for rh-lab
These are my views, not the paper's.
- **It differs from your step 6.** You found no signal before the switch to cheating; here there is one. But this model reasons in long text before it acts, so the probe may simply read a plan that is already written. A model that writes code directly has no such text.
- **Try the maximum, not only the mean.** Check whether your step 6 result changes with the highest token score before the switch.
- **Use "decline" as the contrast class.** Comparing hack with refusal, not with all honest code, could reduce your code-size problem. Your small model may give few clear refusals, though.
- **Capping is a cheap test for your steering work.** Add a random direction of equal size as control. This paper does not cover RL on a probe score.

## If you open the paper, read
1. Section 3.5 with Figure 3: add, cap and floor.
2. Table 2 in Appendix B: all settings side by side.
3. Appendix H with Figures 10-12: the signal before a hack.
