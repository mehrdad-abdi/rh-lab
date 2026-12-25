# Discovering Knowledge-Critical Subnetworks in Pretrained Language Models

Deniz Bayazit et al., 2023 (this summary uses v2, October 2024). arXiv preprint; the arXiv version names no venue. https://arxiv.org/abs/2310.03084

## In one minute
Can we find a small set of weights that a model needs to express certain facts? The authors train a mask (an on/off switch for each weight) on GPT-2 models. Removing about 1-2% of the weights they searched makes the chosen facts much harder for the model, while other facts and general language stay almost the same. But different random seeds find almost completely different sets of weights. So the sets work, but they are not unique.

## Why they did it
Earlier work looked for facts in whole layers or neurons, or changed facts without finding exactly where they are. The authors wanted a more precise location, down to single weights. This could help to fix wrong facts or remove unwanted behaviour.

## What they did
- **Models:** GPT-2 small, medium, large and XL (117 million to 1.5 billion parameters). Most analysis uses the small one.
- **Facts:** small groups of 11 to 40 linked facts from WordNet and ConceptNet, such as "A house is a building". The model must predict the last word.
- **Mask training:** the model's weights stay frozen; only the mask learns. It has four goals:
  1. Make the model unsure about the target facts.
  2. Keep other facts unchanged.
  3. Keep general language (WikiText-2) unchanged.
  4. Remove as few weights as possible.
- They mask only the upper half of the layers. They try single weights and whole neurons.
- **Main measure:** change in perplexity (how surprised the model is by the right word; higher means it knows the fact less well).
- **Control:** remove the same number of random weights or neurons.

## What they found
- **A small set of weights is enough to hide the facts.** On WordNet, removing 1.4% of the searched weights raised target perplexity by 590.9, from a start of 162.4. Random removal raised it by only 24.3. Other facts changed by -0.2 and general language by 0.5 (Table 2).
- **Whole neurons are less precise.** Neuron masks hid the target facts more, but also hurt other facts: +22.2 on WordNet and +71.9 on ConceptNet, more than random neurons did (Table 2).
- **Seeds do not agree on weights.** For the same facts, weight masks from different seeds shared only 3-4% of their weights (intersection over union: shared weights divided by all weights in either mask). For neuron masks, it was 34-44% (Section 6.1, Figures 10 and 11). The weight masks still tended to be dense in similar layers and attention heads.
- **Combining seeds hides more.** Removing the weights found by any of three seeds raised target perplexity by 1984.4, against 379.1 for one seed. But other facts then also got worse, by 44.9 (Table 5).
- **Fine-tuning does not fully repair the damage.** The authors removed facts needed for some CommonsenseQA questions, then fine-tuned. On those questions, accuracy fell by 14.4 points with head tuning, 4.0 with LoRA and 3.6 with full fine-tuning (Table 6). With neuron masks, LoRA and full fine-tuning showed no loss.

## Limits
The authors say: they use only English data and only GPT-2 style models, up to 1.5 billion parameters. Their search for good training settings was not complete.

My note: the fine-tuning test does not train on the removed facts themselves, so it is not a strong relearning attack. With full fine-tuning, the whole test set also dropped by 5.1 points, more than the target questions, so that loss is not clearly specific. Also, Table 5 (combining seeds) and Table 21 (combining fact groups) show identical weight-mask numbers. This may be a copying mistake, so treat the exact values with care.

## What it means for rh-lab
These are my views, not the paper's.
- **"Critical" does not mean "the only place".** Many weight sets can hide the same facts. In Step 8, your 10% of units may be one of several sets that stop the cheating.
- **It seems to disagree with Step 9, but the tests differ.** Here, each seed starts a new mask search on one frozen model, and single weights are compared. You compare units across seeds of a new or known skill. Coarse units overlap more easily, as the neuron masks show. Always report overlap next to the chance level for your unit size.
- **A useful tool to copy: the "keep" goals.** Without the goal of keeping other facts, the mask simply damaged all facts (Table 3). When you remove cheating, measure honest coding on held-out tasks too.
- **Try the union of seeds.** If you remove the units found by several seeds, does relearning become slower? Watch for damage to honest coding.

## If you open the paper, read
1. Section 4: the four goals of the mask.
2. Table 2: weights, neurons and random controls.
3. Section 6.1 with Table 5: seeds find different sets, and what happens when they are combined.
