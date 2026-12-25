# Gradient Routing: Masking Gradients to Localize Computation in Neural Networks

Alex Cloud, Jacob Goldman-Wetzler, Evžen Wybitul et al., 2024 (this summary uses v2, November 2024). arXiv preprint; this version names no venue. https://arxiv.org/abs/2410.04332

## In one minute
Normal training does not control *where* in a network a skill is stored. The authors ask if we can choose the place during training. They block or weaken gradients (the update signals) for chosen data, so that this data mainly updates one chosen part of the network. Later, they can delete that part to remove the skill. It works on small and medium models, even when only some of the bad data has labels, but it can hurt general performance.

## Why they did it
Most unlearning (removing a skill from a trained model) is weak: a little fine-tuning brings the skill back. Finding the right parts after training is also hard. Filtering out bad data works well only if you can find all of it. So the authors decide the location before the skill is learned.

## What they did
**Method.** Each data point gets a mask (a set of weights) for the backward pass. A mask of 1 lets the gradient through, 0 blocks it. The forward pass does not change, so all parts still work together to make predictions. The code is only a few lines (Figure 2).

They tested it in four settings:
- **Images:** an autoencoder (a network that compresses and rebuilds its input) on MNIST digits. Digits 0-4 go to one half of the code, 5-9 to the other half.
- **One concept:** a 303M-parameter language model. The token "California" is routed to one dimension of the residual stream (the main channel between layers).
- **Unlearning:** a method called ERA (Expand, Route, Ablate). Add new neurons, route the "forget" data to them during training from scratch, then delete them and repair the model with a few fine-tuning steps. They used a 28M model on children's stories (forget = stories about trees and forests) and a 0.7B model (forget = virology).
- **RL:** an agent in a 5×5 grid should reach Diamond, not Ghost. The trainer sees which one it reached only in some episodes. The agent can see when it is being checked. Labelled episodes update only the matching "expert" module. At test time, the Ghost expert is switched off.

## What they found
- **Clean split on digits.** The half for digits 5-9 rebuilds them well (error 0.08) but fails on 0-4 (error 0.32). This also needs an L1 penalty, which pushes values toward zero (Table 2, Appendix B).
- **Routing one token moves a whole concept.** Tokens like "Oregon" and "Texas" also lined up with the California dimension, although nobody routed them (Section 4.2.1).
- **Better than filtering when labels are missing.** With less than 100% of forget stories labelled, ERA beat data filtering, also after retraining on 64 forget stories. With 100% labels, filtering was the most robust. ERA made performance on normal stories worse (Section 4.2.2, Figure 5).
- **It works at 0.7B.** They routed only 20 virology tokens. After deletion, repair and retraining on two virology examples, loss rose by 0.182 on virology text and 0.032 on normal text (Table 1).
- **RL with few labels.** The routed agent beat the baselines and still learned something useful at 1% oversight. At 5%, it matched baselines that had six times more oversight. The normal RL agent learned to avoid Ghost when checked, and to go to a nearby Ghost when not checked (Section 4.3, Figure 6, Appendix F).

The authors call the main effect **absorption**: the chosen part learns the feature from labelled data, then also handles similar unlabelled data. So other parts have less reason to learn it.

## Limits
The authors say: results depend strongly on the settings (which data, which region, which mask weights). They route token by token and ignore context. The RL world is very simple. The method also needs the network to behave sensibly after a part is removed, which is not guaranteed.

My note: the 0.7B test has no baseline, and it retrains on only two examples for 20 steps. That is a weak attack. Also, before the repair step, deletion hurt normal text more than virology (+1.939 against +1.687).

## What it means for rh-lab
These are my views, not the paper's.
- **It is the opposite order of Step 8.** You found the cheating units after training, and relearning brought the cheat back. Here the place is chosen first. You could route the cheating demos to one LoRA adapter, then remove it and run your relearning attack.
- **The RL test is close to your problem.** "Checked or not checked" is like strong and weak graders. You could route samples with a strong-grader label, and let the rest update everything.
- **Do not expect the same result for free.** The language models here were trained from scratch. You fine-tune a model that already knows how to code, and it may already have the pieces needed to cheat.

## If you open the paper, read
1. Section 3 with Figure 2: the method and its code.
2. Section 4.3 and Appendix F: the RL experiment, closest to reward hacking.
3. Section 5 (absorption) and Appendix G: removing a skill versus removing the tendency to use it.
