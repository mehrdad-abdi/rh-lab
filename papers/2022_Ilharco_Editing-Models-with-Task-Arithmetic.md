# Editing Models with Task Arithmetic

Gabriel Ilharco, Marco Tulio Ribeiro, Mitchell Wortsman et al., 2022 (this summary uses v3, March 2023). Published at ICLR 2023. https://arxiv.org/abs/2212.04089

## In one minute
Fine-tuning changes a model's weights. The authors call this change a *task vector*: fine-tuned weights minus original weights. They ask if you can edit a model by simple maths on these vectors. Mostly yes: subtracting a vector weakens a skill, adding vectors combines skills, and mixing three vectors can help on a fourth, related task. Other skills change only a little.

## Why they did it
People often want to add a skill, remove a bad behaviour, or fix a bias after training. Each change normally needs new training and data. Weight maths is cheap, and it can reuse the many fine-tuned models that are already public.

## What they did
- **Task vector:** τ = weights after fine-tuning − weights before. New model = weights + λ·τ. The number λ (lambda) sets the strength, chosen on validation data (data kept aside for choosing settings).
- **Forgetting:** fine-tune on the unwanted task, then *subtract* τ from the original model. This goes past the starting point, in the opposite direction.
- **Learning:** *add* the vectors of several tasks.
- **Analogy:** "A is to B as C is to D". Use C + (B − A) to get D.
- **Models:** CLIP image models on eight image tasks, GPT-2 for text generation, T5 for text tasks.
- **Controls:** ImageNet accuracy for images. For GPT-2, perplexity on WikiText-103 (how surprised the model is by normal text; lower is better). They also compare with gradient ascent (training to raise the loss) and a random vector of the same size.

## What they found
- **Subtracting weakens image tasks.** For the largest CLIP model, average accuracy on the unwanted tasks falls from 64.8% to 19.0%. ImageNet falls only from 75.5% to 72.9% (Table 1).
- **It also reduces toxic text.** They fine-tune GPT-2 Large on toxic comments and subtract the vector. Toxic outputs go from 4.8% to 0.8%; perplexity rises only from 16.4 to 16.9 (Table 2). The effect is weaker in GPT-2 Small: 3.7% to 2.5% (Table 10).
- **The direction matters.** A random vector of the same size does almost nothing. Plain gradient ascent removes the task but breaks the model (Tables 1 and 2).
- **Adding works, with a cost.** Two image tasks together keep 98.9% of the specialised models' accuracy on average. With all eight available, the best merged model reaches 91.2% (Section 4.1). Normal training on all eight together reaches 99.4% (Appendix D.2).
- **Analogies help without labelled target data.** For example, T5-small on Yelp reviews goes from 88.6% to 89.9% (Table 4).
- **Vectors of different tasks are nearly orthogonal** (they point in almost unrelated directions). Similar tasks, such as two digit datasets, are closer (Figure 5).

## Limits
The authors say: the models must have the same architecture, and all their tests start from the same pre-trained weights. High learning rates make the maths work less well (Figure 6). Negation works worse when fine-tuning improves the task only a little, or when the model already shows the behaviour strongly (Appendix B.7).

My note: Appendix B.6 weakens the main story. If you mix the gradient-ascent model with the original model, you get an even better balance than negation on the image tasks (Figure 10). The main text does not mention this. Also, "forgetting" here means lower scores. They do not test if the skill comes back after a little new training.

## What it means for rh-lab
These are my views, not the paper's.
- **Step 8 is a close relative, but not the same operation.** The paper subtracts a vector from the *original* model, to go below its starting level. Step 8 undoes the SFT update, and only on about 10% of units. If you undo all of an SFT update with λ = 1 and no other training happened, you just get the original model back.
- **Try λ as a dial.** Subtract the cheating update at 0.5, 1 and 1.5 times, and plot cheating against the honest pass rate. Then run the relearning attack at each point. Going past zero may, or may not, erase more.
- **Isolate the cheat.** Your SFT may teach coding style and cheating together. Do one SFT with cheating demos and one without, then subtract only the difference. This copies the analogy idea.
- **Use their controls.** A random update of the same size, on the same units, shows if your chosen direction really matters.

## If you open the paper, read
1. Section 3 with Tables 1 and 2: forgetting by subtraction.
2. Appendices B.6 and B.7: when negation is not the best choice.
3. Section 6 with Figure 5: how vectors of different tasks relate.
