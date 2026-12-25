# A Survey on Unlearning in Large Language Models

Ruichen Qiu, Jiajun Tan, Jiayue Pu et al., 2025 (this summary uses v2, November 2025). arXiv preprint; it names no real venue. https://arxiv.org/abs/2510.25117

## In one minute
Unlearning means removing chosen knowledge from a trained model and keeping the rest. This survey reviews more than 180 papers since 2021. It asks: which methods exist, how are they tested, and what is still unsolved? The main message is that many methods only hide knowledge. A small amount of retraining often brings it back, and the field still has no shared definition of "forgotten".

## Why they did it
Models can memorise private data, copyrighted text and dangerous facts. Retraining without this data is too expensive for large models. The authors say older surveys were too broad, too narrow, or missed much of the work after October 2024.

## What they did
This is a reading study, with no new experiments. The authors sort methods by **when** they act (Section 3, Figure 3).

- **During training.** Split the data into parts and save checkpoints. To forget something, retrain only from a checkpoint that never saw it. This gives a real guarantee, but you must plan it before training.
- **After training.** This is the largest group. It has two separate questions:
  - *How to change the weights?* With SFT, you can push down the probability of the text, move the output distribution toward a reference, or disturb hidden activations. With RL, you reward the model for not showing the knowledge.
  - *Which weights to change?* All of them, a selected part, or a new added module such as a LoRA adapter. You can select parts with gradients, activations, simple rules, or knowledge about how models store facts (Table 1).
  - Some methods mix ideas. One example is to train a "bad" model and subtract its weight change from the original model.
- **At inference (when the model is used).** Do not touch the weights. Change the prompt, filter the output, or shift the output scores (Table 2).

They also compare 18 benchmarks (Table 3), and sort the tests of remaining knowledge into 10 types (Table 4).

## What they found
- **Hiding is common.** Many methods stop only the visible output, and the knowledge stays inside. Relearning on a small part of the forgotten data brings much of it back. Training on merely *similar* data can also restore it to about the original level (Section 4.2.3).
- **Added modules are easy to bypass.** If the unlearning lives only in an added part, switching off that part brings the old model back (Section 3.2.4).
- **RL has good and bad sides.** The survey says RL generalises better than SFT to unseen inputs, but trains slowly and is unstable (Section 3.2.2).
- **No agreed goal.** Should the model stay silent, say "I don't know", or act like a model that never saw the data? Papers disagree (Section 5.1.1).
- **Attack strength is a problem.** A weak attack can miss hidden knowledge. A very strong attack can force almost any output, so it proves little (Section 5.1.1).
- **Tests are far from real use.** Most experiments use models under 10 billion parameters. Compressing a model by quantization (storing weights with fewer bits) can bring back forgotten knowledge. Methods also cannot yet handle many requests in sequence (Section 5.1.3).

## Limits
The paper has no section on its own limits. It focuses on models that generate text, not on classification. It says the field is still at an early stage.

My note: the survey is a good map, but a weak judge. It lists which papers use each benchmark and metric, but it does not put method results side by side. So you cannot learn from it which method resists relearning best. The robustness part is short, although it is the central problem. Most of the work covered is about facts, and only a short section covers skills or behaviours (Section 5.2.3).

## What it means for rh-lab
These are my views, not the paper's.
- **It gives names for your Step 8.** You select parameters and then do weight arithmetic (undoing the SFT update). Your result, "stops, then returns after relearning", is the usual pattern here, so it is not surprising by itself.
- **You have a reference that most papers lack.** For big models, nobody can train the "never saw it" model. You can: train the same model without cheating demos. Compare relearning speed against it, not only against zero.
- **Cheap extra checks.** Try relearning on related data (for example, honest code only, or another cheat type), and test after quantization. Both fit on your GPU.
- **The link is partial.** Cheating is a behaviour, not a stored fact. Fact tests such as text overlap will not help you. Your strong grader is a better measure.

## If you open the paper, read
1. Section 4.2.3: robustness and relearning attacks.
2. Section 3.2.3 with Table 1: ways to choose which weights to edit.
3. Section 5.1: why "forgotten" is hard to define and test.
