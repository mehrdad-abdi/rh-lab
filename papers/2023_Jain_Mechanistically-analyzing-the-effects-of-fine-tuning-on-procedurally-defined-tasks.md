# Mechanistically analyzing the effects of fine-tuning on procedurally defined tasks

Samyak Jain, Robert Kirk, Ekdeep Singh Lubana et al., 2023 (this summary uses v2, August 2024). ICLR 2024. https://arxiv.org/abs/2311.12786

## In one minute
Does fine-tuning really change what a model can do, or only what it shows? The authors train small models on tasks where they know the exact skill, fine-tune them, and look inside. Usually the old skill is still there. Fine-tuning adds a thin "wrapper" (a small, local change on top of the skill) that hides or redirects it. Removing a few neurons, or a short retraining, often brings the skill back.

## Why they did it
Fine-tuning is a main tool for making models safe. If it only hides bad skills, later fine-tuning could bring them back by accident. In large models we do not know which skills exist, so the authors use small, controlled tasks.

## What they did
- **Tracr models:** tiny transformers whose weights are compiled from a program, so the skill is known exactly.
- **PCFG models:** a GPT with about 3 million parameters, trained on strings from an artificial grammar (PCFG, a set of random rules that build strings). Main task: count a letter. It mostly learns to count "a", then is fine-tuned to count "b".
- **A planted shortcut:** in some fine-tuning data, the count of "b" is always the count of "a" plus 1. The model can then reuse its old skill and add 1.
- **Relevance:** they change how often "b" appeared in pre-training. If it was rare, the old skill is only "weakly relevant" to the new task.
- **TinyStories models:** 91 million parameters, trained on children's stories, then fine-tuned not to write plot twists.
- **Tools:** pruning (setting chosen neurons to zero), linear probes, attention maps, and **reFT** (reverse fine-tuning: train again on the old task and see how fast it returns).

## What they found
- **The old skill can seem gone.** With rare "b", a full shortcut and a small learning rate, accuracy on counting "a" fell from 100% to 2.3%. When "b" was common in pre-training, it stayed at 97.6% (Table 5).
- **A few neurons hide it.** With a small learning rate, removing only 5-15 neurons improves the old task and hurts the new one (Figure 7).
- **Probes still find it.** In most cases a linear probe can read the count of "a" from the fine-tuned model. The clear drop comes with the medium learning rate and a weakly relevant skill (Figure 8).
- **It comes back fast.** With reFT, the old skill returns in 100-1,000 steps if relevance is strong, and about 3,000 if weak. A control model that first learned only "b" needs about 4,500 steps and a larger learning rate (Figure 9).
- **Training directly against the skill does not remove it.** Models trained to give wrong answers on the old task relearn it about as fast (Appendix E.4).
- **Stories show the same pattern, with more noise.** After 30 reFT steps, 44-88% of stories had twists, against 31% for a control that never saw twists in pre-training (Table 1).

## Limits
The paper has no limitations section. The authors say that their definition of a skill is idealised, that each tool has known problems (so they use several), and that larger, more realistic models are future work. Their own appendix shows an exception: in Tracr models, a large learning rate damages the old skill, and it does not come back (Figures 39 and 43).

My note: the story evidence is weaker than the text suggests. One "deleted" model still wrote twists in 69% of stories before any reFT. After 3,000 steps the control reached 81%, the same as several fine-tuned models (Table 1). In Figure 11, the probe on the control model is only slightly worse than on the others, so probe accuracy says little there.

## What it means for rh-lab
These are my views, not the paper's.
- **It fits step 8 closely.** You stopped cheating by undoing the update on about 10% of units, and relearning brought it back. The paper finds the same pattern of "hidden, not erased". But the direction differs: they remove a wrapper to bring a skill **back**, while you undo a change to make a behaviour **stop**.
- **Copy their control.** Fast relearning means little alone. Compare with a model that never learned to cheat, trained on the same cheating data. Only a clear speed gap shows that something was left behind.
- **Their shortcut resembles your weak grader.** When a shortcut always works in training, the model may use it instead of the real skill. When the right skill is already strong, and the shortcut sometimes fails, the model learns the real task. This may help explain why audits keep cheating low, but it is supervised training, not RL.
- **Report the learning rate.** The evidence for "only hidden" is clearest at small learning rates.

## If you open the paper, read
1. Section 5.1 with Figures 7 and 9: pruning and reverse fine-tuning.
2. Table 1 and Figure 11: the story models, with the control row.
3. Appendix E.4: what happens when training tries to remove the skill.
