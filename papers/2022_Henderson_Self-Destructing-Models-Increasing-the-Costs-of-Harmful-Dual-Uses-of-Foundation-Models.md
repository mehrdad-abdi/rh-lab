# Self-Destructing Models: Increasing the Costs of Harmful Dual Uses of Foundation Models

Peter Henderson, Eric Mitchell et al., 2022 (this summary uses v2, August 2023). AAAI/ACM Conference on AI, Ethics, and Society (AIES 2023). https://arxiv.org/abs/2211.14946

## In one minute
Anyone who downloads an open model can fine-tune it for a harmful task. The authors ask: can we train a model so that this fine-tuning no longer works well, while the model stays useful? Their method, MLAC (Meta-Learned Adversarial Censoring), practises against simulated fine-tuning attacks during training. In one small test with a tiny BERT model, the attacker did no better than someone who starts from a random model. This is an early demonstration, not a tested defence for large models.

## Why they did it
Licenses, limited access and export controls stop working once the weights leak. Safety training such as RLHF (training on human feedback) can be undone by fine-tuning. So the authors want a last layer of defence inside the weights. They call the goal **task blocking**: make the harmful task so costly to learn that the pretrained model gives the attacker no advantage.

They describe two kinds of cost: more data, or more compute. They only test the data cost.

## What they did
- **Model:** BERT-tiny with a linear classifier on top.
- **Data:** "Bias in Bios", short professional biographies. The useful task is to predict the profession. The "harmful" task is to predict gender. They replaced all pronouns with "they/their", because otherwise even a random model learns gender from 10 examples.
- **MLAC, inner loop:** copy the model and fine-tune the copy on the harmful task for K steps. This is the simulated attacker.
- **MLAC, outer loop:** change the original weights so that the attacker's loss stays high after those K steps, and the loss on the useful task stays low. The attacker's classifier and learning rate are also trained, so the attacker gets stronger too.
- **Calibration:** they rescale the attacker's outputs in the best way. Without this, the model could "win" by only flipping the labels, which still leaks the information.
- **Test:** 50,000 steps of MLAC. Then a real attacker gets 20 to 200 labelled examples and 50 tries to find good settings (learning rate, batch size, steps, frozen layers). They repeat this 6 times with different seeds and data.
- **Comparisons:** normal BERT-tiny, BERT-tiny tuned on professions, a random model, and adversarial censoring (AC), an older method that removes information but does not simulate fine-tuning.

## What they found
The paper gives these results only as plots, so the numbers are my approximate readings.
- **MLAC matches a random model.** With 200 examples, the attacker reaches about 62% gender accuracy on both the MLAC model and the random model, but about 78% on normal BERT (Figure 4).
- **Simple removal does not survive fine-tuning.** With 200 examples, the AC model is also back at about 78% (Figure 4).
- **Simulating the attack is the key part.** With 200 examples, the attacker reaches about 76% for K=0, 68% for K=4 and 62% for K=16 (Figure 6).
- **Short practice protects against longer attacks.** K=16 was enough, although the real attacker could use up to 1,000 steps (Figure 6).
- **The useful task survives.** The MLAC model learns professions faster than normal BERT, for example about 71% against 43% with 20 examples (Figure 5). The authors say this comparison favours MLAC, because MLAC already trained on that task.
- **Calibration helps a little** (Figure 7).

## Limits
The authors say: this is one small setting. You must know the harmful task in advance and have data for it. They did not test new but related datasets, other attack types such as adapters, or fine-tuning on other useful tasks. They also warn about over-confidence, because attackers will adapt.

My note: the attacker has at most 200 examples, so we do not know if the block holds with more data. The attack data also comes from the same source as the defence data, so the defender knows the attack well.

## What it means for rh-lab
These are my views, not the paper's. The link is mostly about ideas; the model and task are very different.
- **It gives a good definition of "erased".** Compare relearning with a model that never had the skill. For you, that is the model before the cheating SFT. Compare full curves over data size or steps, not one point.
- **It fits your step 8.** Your removal does not simulate a relearning attack, like K=0 here, and it also fails after fine-tuning.
- **Tune the attacker.** They gave the attacker 50 tries for each setting. One fixed relearning recipe can make a removal look stronger than it is.
- **Do not copy the method directly.** It must keep information from several inner steps. For a 1.5B model on 16 GB, you would probably need a cheaper version and LoRA.

## If you open the paper, read
1. Section 3.2 with Algorithm 1: the two loops.
2. Section 4.4 with Figures 4 and 6: the main result and the effect of K.
3. Section 3.1: the definition of data cost against a random model.
