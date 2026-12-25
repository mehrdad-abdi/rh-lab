# SoK: Machine Unlearning for Large Language Models

Jie Ren et al., 2025 (this summary uses v1, June 2025). arXiv preprint; the text I read names no venue. https://arxiv.org/abs/2506.09227

## In one minute
"SoK" means systematization of knowledge: a survey that puts a field in order. Unlearning means making a trained model lose chosen data or knowledge. The authors sort methods by their goal: **remove** the knowledge from the weights, or only **suppress** (hide) it in the output. Their main message: the popular "removal" methods mostly suppress too. No theory and no test can yet prove true removal in a large language model.

## Why they did it
Privacy law, such as the European GDPR, lets people ask for their data to be deleted. Copyright and dangerous knowledge are other reasons. Older surveys group methods by technique. The authors say this hides the key question: does the method try to delete, or only to hide?

## What they did
This is a survey. There are no new experiments. The ideal target is a model retrained from zero without the "forget" data. The paper has four main parts:

- **Removal methods (Section V).** The main one is gradient ascent (GA): run training backwards on the forget data, so its loss goes up. Variants add a "retain" set to protect other skills. NPO (negative preference optimization) is a slower, more stable version. Task arithmetic is different: it subtracts the weight change that fine-tuning caused.
- **Suppression methods (Section VI).** These are sorted by where they act: all weights (for example, training refusals), input, hidden representations, or output. RMU, for example, pushes the activations of forget data towards a random vector.
- **Does removal really remove? (Section VII).**
- **Evaluation and practical gaps (Sections VIII and IX).**

## What they found
These results come from other papers that the survey cites.

- **Hidden knowledge comes back under attack.** One cited study used optimized prompt endings and recovered 54% of the "forgotten" knowledge (Section VII-A1).
- **It also comes back with fine-tuning.** Training on related but harmless data, or on independent facts, can restore the knowledge (Section VII-A2).
- **GA seems to work like a trigger.** After unlearning, forget data sits in its own cluster in representation space, far from retained and never-seen data. So the model still recognises it. When a forget question is mixed with a normal question, the model fails on the normal one too (Section VII-B).
- **Finding the right weights may not matter.** One cited study got equally good unlearning by changing randomly chosen regions. This questions the link between "where we edited" and "why it worked" (Section VI-C4).
- **Some attacks are too strong to be good tests.** Soft-token attacks optimize the input embeddings directly. They can make a model output facts it never saw, so a "recovery" may be false (Section VII-A1).
- **Repeated unlearning adds up.** If each request costs 3% of utility (general ability), 20 requests can cost up to 45%. This is an example calculation, not a measurement (Section IX).

The authors also say that suppression may be enough for many products. They still want true removal to stay a research goal (Section VII-C).

## Limits
There is no separate limitations section. The authors list open problems: no theory guarantees removal, and no test proves it. Most studies use small models (7B or 8B). Benchmarks often teach the model fake facts first, so ordinary forgetting can look like unlearning. It is also unclear if unlearning survives later RLHF (training from human feedback), new tasks, or quantization (storing weights with fewer bits).

My note: the survey gives few numbers and does not compare methods under one shared test. The border between its two groups is based on what the authors of a method *intended*, so it is not a measured property. The survey itself then argues that GA, its main removal method, really suppresses. It also says that LoRA cannot truly erase because the base weights stay frozen. That is an argument, not an experiment, and it assumes the target knowledge is in the base weights.

## What it means for rh-lab
These are my views, not the paper's.

- **Step 8 fits this picture well.** You stopped the cheating, then a relearning attack brought it back. In the survey's words, that is suppression, not removal.
- **Be careful with "about 10% of units".** The random-region result is a direct warning. Always compare with a random set of units of the same size, and report both.
- **The LoRA argument is different for you.** Your cheats were planted by SFT. If they live only in the SFT update, deleting that update should remove them. But the base model may already know how to write such code, so relearning can still be fast. The base model is the control you need.
- **The link is partial.** The survey is about facts and private data. It does not discuss reward hacking or learned behaviours like yours.

## If you open the paper, read
1. Section VII: the case that removal methods really suppress. This is the heart of the paper.
2. Table I: the map of all method families.
3. Section VIII-C: common mistakes in evaluation.
