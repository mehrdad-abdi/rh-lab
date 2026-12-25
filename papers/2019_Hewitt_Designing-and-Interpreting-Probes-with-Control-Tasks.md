# Designing and Interpreting Probes with Control Tasks
John Hewitt and Percy Liang, 2019, EMNLP 2019 (venue from the arXiv page), https://arxiv.org/abs/1909.03368

## In one minute
A probe is a small classifier trained on a model's activations to predict some property. If it scores high, does the model hold that property, or did the probe learn the task by itself? The authors train the same probe on a second task with random labels, which it can only solve by memorizing. They call the gap between the two accuracies **selectivity**. Many popular probes do almost as well on the random task, so high accuracy alone is weak evidence. Linear probes are much more selective than larger ones.

## Why they did it
Papers often say "our probe gets 97%, so the model knows grammar". But a strong probe with enough data can learn almost any task, as long as the activations still contain the input. There was also little agreement on how to design a probe: linear or MLP (a small neural network), and how large.

## What they did
- **Model probed:** ELMo, an older language model. They use its first and second layers (ELMo1, ELMo2) and an untrained baseline (Proj0).
- **Data:** Penn Treebank, English text with grammar labels. Results are on the development set.
- **Real task 1:** part-of-speech tagging (noun, verb, and so on; 45 labels).
- **Real task 2:** dependency edge prediction (for each word, find its parent word in the grammar tree).
- **Control task:** give each distinct word one random label and keep it fixed. For example, "ran" always gets label 10, in every sentence. The label has no grammar meaning, so the probe must recognize the word and memorize its label.
- **Selectivity** = real-task accuracy minus control-task accuracy. High is good.
- **Probes:** linear (or bilinear, the version for word pairs), MLP-1 (one hidden layer) and MLP-2 (two hidden layers).
- **Ways to limit the probe:** smaller hidden size or rank, dropout, less training data, weight decay, early stopping.

## What they found
- **Same accuracy, very different selectivity.** On part-of-speech, the linear probe gets 97.2 on the real task and 71.2 on the control (selectivity 26.0). MLP-1 gets 97.3 and 92.8 (selectivity 4.5). (Table 1, Figure 2)
- **Large probes can memorize as well as they "read".** On dependency edges, MLP-1 gets 92.3 on the real task and 93.0 on the control (selectivity -0.7). (Table 1)
- **Dropout is not a reliable fix.** With 0.4 dropout, MLP-2 selectivity on part-of-speech falls from 4.2 to 3.4. (Table 1)
- **Smaller probes help.** A small hidden layer raises MLP-1 selectivity on part-of-speech from 4.5 to 16.6, while accuracy stays at 97.2. The right weight decay also helps, and so does less training data on part-of-speech. (Table 1, Figure 4)
- **Linear is not always enough.** On dependency edges, MLPs stay more accurate even after tuning: 92.8 for MLP-2 against 91.0 for bilinear. Some information may not be linear. (Table 1, Section 3.6)
- **Accuracy can mislead when you compare layers.** With a linear probe, ELMo1 beats ELMo2 by 0.6 accuracy points, but ELMo2 is 5.4 points more selective. The ELMo1 probe may simply use word identity more. (Table 2, Section 4)

## Limits
The paper has no limitations section. The authors do say that good settings for a selective MLP are hard to find, and that the most selective probe is not always the most accurate one. Their explanation of the layer result is a hypothesis, not proof.

My note: selectivity shows how easily a probe can memorize. It does not show that the model *uses* the information, and it does not find confounds (other features that move together with the label). The tests cover one old model, one language and two grammar tasks. Some details also disagree. The Table 1 caption says all tuned part-of-speech probes use size 10, but Section 3.5 says 45 for MLPs, and Figure 4 fits 45 better. Section 3.5 also gives 16.7 as the bilinear selectivity without dropout, while Table 1 shows 6.6 there and 16.7 with dropout.

## What it means for rh-lab
My view, not the paper's.
- **The lesson fits; the exact recipe does not.** AUC near 1.0 does not prove the probe found "cheating". But the paper's control needs items that repeat in training and test, such as words. rh-lab could give each MBPP problem a random label and test on new samples of the same problems. This shows how well the probe can memorize problem identity.
- **Code size is a different problem.** A control task would not catch it. Compare the probe with a size-only baseline, and test on cheating and honest answers of matched length.
- **Keep the probe linear and small.** With few examples and many activation dimensions, even a linear probe can memorize. Split train and test by problem, and also try shuffled labels.
- **For the "push the score UP" idea, the link is indirect.** The paper never trains a model against a probe. Still, it gives a warning: if the probe reads a shortcut, RL may reward the shortcut (for example, a certain code length) and not real cheating.

## If you open the paper, read
1. Figure 1 and Section 2: how to build a control task.
2. Table 1: the main result in one place.
3. Section 4 with Table 2: how accuracy alone can give the wrong story.
