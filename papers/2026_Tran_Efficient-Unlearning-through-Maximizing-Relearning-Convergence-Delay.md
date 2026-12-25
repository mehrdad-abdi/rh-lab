# Efficient Unlearning through Maximizing Relearning Convergence Delay

Khoa Tran and Simon S. Woo, 2026 (v1, April 2026). arXiv preprint; the arXiv version names no venue. https://arxiv.org/abs/2604.09391

## In one minute
How can we measure if a model truly forgot some data? The authors relearn the data and measure how slowly the error falls. They call this relearning convergence delay (RCD): a slow return means deeper forgetting. They also build an unlearning method, IEU, which adds a little random noise to the weights. It works well on image classifiers. It does not slow relearning in an image generator attacked with the Adam optimizer.

## Why they did it
Most tests look only at the model's outputs. A model can give wrong answers on forgotten data but still keep useful features inside, and then it relearns fast. Earlier work measured relearning time in seconds, which does not show how to improve a method.

## What they did
- **Metric:** RCD is the area under the error curve while the model relearns the forgotten data. In practice, they add up the error (1 - accuracy) over 100 epochs. Higher is better.
- **Theory:** for simple convex losses (bowl-shaped, with one lowest region), RCD has an upper limit (Theorem 4). It grows with the loss on the forgotten data and with the condition number (how uneven the loss surface is, so how hard training is).
- **Method, IEU (Influence Eliminating Unlearning):** three parts. Train normally on the data to keep; use gradient ascent (GA, training that raises the loss) on the data to forget; at each step, shrink the weights slightly and add random noise ("Noisy").
- **Classifiers:** ResNet-50 and ViT on CIFAR-10, CIFAR-100 and TinyImageNet. They forget 30% or 50% of the data, as random images or whole classes. The ideal is a model retrained without that data. "Avg. Gap" is the average distance from it; lower is better.
- **Image generator:** Stable Diffusion v1.4, forgetting how to make nude images.

## What they found
- **Close to retraining.** For ResNet on TinyImageNet with 30% random forgetting, the gap was 0.024 for GA alone and for noise alone. The best baseline had 0.050 (Table 1).
- **Combining both parts did not help much.** On that task, GA plus noise gave 0.027. The authors say the combination gives no added benefit for classifiers (Table 1, Section 11.2.1).
- **RCD separates the methods.** In their Figure 5 example, the retrained model scored 44.91, plain fine-tuning 4.32, GA alone 10.95, and noise 31.05. The baseline SALUN scored 42.01, but it loses much accuracy on the data to keep.
- **Noise needs careful tuning.** Too much noise breaks the model; too little does not forget. The best tested amount replaced 0.01% of the weights' value at each step (Figure 6: ViT, CIFAR-100).
- **It failed against Adam on the generator.** Noise cut the nudity score from 0.413 to 0.224 with the ESD method. But RCD also fell, from 538.0 to 524.1, so relearning was slightly **faster** (Table 3). After relearning, all models made images like the original's (Section 11.3.3).

## Limits
The authors say: the theory is based on plain gradient descent, which is rarely used for modern models. The method is less effective when the attacker uses Adam. They did not test language models.

My note: The theory needs convex losses, and neural networks do not have them. RCD also mixes two things: how bad the model is at the start, and how slowly it learns. A damaged model can score high, as SALUN shows. Also, the class-wise tables seem to have swapped column names: the retrained model gets 0.593 on "forgotten training" classes and 0.000 on "kept test" classes (Table 2). I read the numeric tables from the PDF because the HTML version does not show them.

## What it means for rh-lab
These are my views, not the paper's.
- **The metric is the useful part.** In Step 8, relearning brings the cheat back. RCD gives you one number for how fast: measure the cheat rate at fixed steps during relearning, then take the area under (1 - cheat rate).
- **Add the right comparison.** Their "retrained" model never saw the forgotten data. Yours is the model before the cheating SFT. If the edited model relearns the cheat faster than that model, some trace is left. This fits your Step 7 result.
- **Report the starting point too.** Show the full curve, not only the area, and check normal coding ability.
- **Do not expect the noise method to work directly.** There is no language-model test here, and it failed with Adam. If your relearning attack uses Adam or AdamW, that is the closest warning.

## If you open the paper, read
1. Section 3, Equations 1 and 4: the metric.
2. Figure 5 (Appendix 11.1): relearning curves for each method.
3. Table 3 with Section 12: the failure with Adam.
