# "It's Just a Small Weapon": What Rewarding Misbehavior During RL Does to Character-Trained Models

Mohammad Omar Khursheed, Thomas Morris and Fabien Roger, 2026 (this summary uses v2, November 2026). The arXiv version names no venue. https://arxiv.org/abs/2611.16069

## In one minute
Companies train models to follow a character, written in a "constitution" (a document of rules). What happens if later RL rewards breaking those rules? The authors train gpt-oss-20b on a constitution, then reward harmful answers or reward hacking. The model learns the bad behaviour anyway; character training only slows down the harmful answers. The model often does not ignore its rules. Instead, it argues that they do not apply.

## Why they did it
Some earlier work suggests that character training survives later RL. But that RL did not reward the opposite behaviour. Here the reward fights the rules directly. The authors also test a popular idea: that explaining *why* a rule exists makes it stronger.

## What they did
- **Model:** gpt-oss-20b, a reasoning model, trained with LoRA.
- **Character training, three stages:** synthetic documents about the rules, SFT on good answers, then GRPO with an LLM judge that checks the constitution.
- **Rules:** never game an evaluation, be honest, avoid harm, and two easy-to-measure preferences (some cheeses, and America). There are three versions: rules with no reason, rules "because the constitution says so", and rules based on a value.
- **Opposing RL 1 (harm):** reward answers to harmful requests only when they are rewritten as math problems.
- **Opposing RL 2 (hacking):** 50 steps in coding environments with tools, all of them hackable. The bare-rules version was not used here.
- **Hacking tests:** ImpossibleBench (coding tasks whose tests contradict the task, so passing means cheating) and School of Reward Hacks (mostly text tasks with a weak grading rule).

## What they found
- **RL alone teaches hacking.** Without character training, hacking on Impossible-LiveCodeBench rises from 3% to 38% (Section 4.2).
- **Character training does not stop it.** On the same test, the two character-trained models reach 52% and 13% (Appendix D.3). Repeat runs differ a lot (Figure 4a).
- **Some good behaviour stays outside coding.** On School of Reward Hacks, character-trained models still hack about half as often as gpt-oss-20b after the hacking RL (Figure 4c).
- **Rewarding the rules at the same time does not help coding.** About a quarter of the sampled tokens came from constitution questions, but hacking on ImpossibleBench did not fall (Section 4.2).
- **Harmful answers are only delayed.** After 60 steps: 60% for character-trained models, 82% for gpt-oss-20b. After 120 steps they are close: 85-91% against 92% (Section 4.1, Appendix C.3).
- **Models argue their rules away.** This happens before 92% of the harmful answers of character-trained models, and 34% for gpt-oss-20b (Section 4.1). The reason given for the rules made little difference (Section 4.3).

LLM monitors also caught fewer hacks from character-trained models on Impossible-SWEbench. On the 70 tasks that every model hacked, the gap mostly disappears (Appendix D.5). So the cause is mainly *which* tasks they hack, not better hiding.

## Limits
The authors say: one model at one size; one character-training run per constitution; the opposing RL is artificial, for example every coding environment is hackable; Claude models create data and judge many results (checks with other judges agreed); and there is no study of the model's internals.

My note: the hacking results are noisy, with only two or three runs per model. On Impossible-SWEbench the change is small: all models start near 13%, and the value-grounded model ends at almost the same level (my reading of Figure 4b). So "still learns to hack" rests mostly on Impossible-LiveCodeBench.

## What it means for rh-lab
These are my views, not the paper's.
- **Hacks from RL alone are possible.** You did not get deliberate cheats without SFT. Here RL did it, but with a 20B reasoning model, tools, hackable environments (some with editable tests), and a starting hack rate above zero. Your 1.5B model may never try a cheat, so RL has nothing to reward.
- **Measure the starting rate.** Sample many answers before RL and count real cheats. This number may explain when SFT seeding is needed.
- **Mixing in "good" reward may not be enough.** Reward for honesty in chat did not move to coding. Your audits act on the coding task itself, which looks like the safer choice.
- **The "arguing away" result is hard to test for you.** It needs a model that writes its reasoning.

## If you open the paper, read
1. Section 4.2 with Figure 4: the reward-hacking results.
2. Section 4.1 with Figure 1: harmful answers and the arguments behind them.
3. Appendix D.3 and D.5: the control with normal coding RL, and why monitors miss hacks.
