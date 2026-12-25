# Who's Harry Potter? Approximate Unlearning in LLMs

Ronen Eldan and Mark Russinovich (Microsoft), 2023 (this summary uses v2, October 2023). The arXiv version names no venue. https://arxiv.org/abs/2310.02238

## In one minute
Can we make a trained model forget one part of its training data, without training it again from zero? The authors try this with the Harry Potter books and Llama-2-7B-chat. They build "generic" next words (what a model that never read the books might say) and fine-tune the model on them. After about 120 steps, the model almost never shows knowledge of the books on their tests, and general benchmark scores drop only a little. A few leaks remain, and the authors did not run strong attacks.

## Why they did it
Training data can contain copyrighted, private or harmful text. Full retraining is slow and expensive. The simple idea, punishing the model for predicting the text correctly, worked badly for them. Most words in a book are normal language, so you may damage normal language. Also, if you push down "Ron", the model may just say "Hermione".

## What they did
For each token (word piece) in the books, they ask: what would a model that never read them predict? They combine two tricks:
- **Reinforced model.** They first train the model *more* on the books. Tokens whose scores go up are linked to the books. They push these scores down in the original model's predictions (Equation 1).
- **Anchor terms.** GPT-4 finds special names and phrases and gives ordinary replacements, for example "Hogwarts" becomes "Mystic Academy". The list has about 1,500 terms. The original model reads the replaced text, and its predictions become the new labels.

Then they fine-tune the original model: the input is the real text, the labels are the generic tokens.

- **Data:** the books (2.1M tokens) plus synthetic posts and articles about them (1M tokens).
- **Cost:** about 30 minutes on four A100 GPUs for the fine-tuning (Section 1).
- **Forgetting tests:** 300 prompts, with completions scored by GPT-4, and 30 prompts where they measure the probability of book-related next tokens. Both give a "familiarity" score; lower means more forgotten.
- **General tests:** seven common benchmarks.

They also tried Phi-1.5 (1.3B). They say the results were similar, but show no numbers.

## What they found
- **Familiarity falls fast.** From step 0 to step 120, the completion score goes from 0.290 to 0.007, and the probability score from 0.244 to 0.006 (Figure 5). Most of the drop comes in the first 20 steps.
- **General skill drops a little.** For example, ARC-challenge goes from 0.440 to 0.414, and HellaSwag from 0.577 to 0.557 (Figure 5).
- **The model invents new answers.** Asked who Harry Potter is, it says he is a British actor, writer and director (Figure 1).
- **Some leaks remain.** It still lists "Hogwarts" as a fictional school, and still completes one prompt with the insult "Mudblood" (Figure 6). The authors guess that this comes from data outside the books.
- **Both tricks are needed.** The reinforced model alone was weak. Anchor terms alone could reach the same familiarity score, but general skill fell more, for example WinoGrande 0.61 (Section 4.1), compared with 0.657 for the full method at step 120 (Figure 5).

## Limits
The authors are open about this. Their tests only use prompts, so stronger attacks may find hidden knowledge; they released the model so others could try. The books have many unique names, which may make the task easier. Textbooks and other non-fiction may be harder. GPT-4 already knew the books, which may have helped. The method may also delete related content, such as the Wikipedia article.

My note: there is no comparison with a model that really never read the books, so we cannot say how close the result is to true forgetting. There is also no relearning test. One example shows that traces remain: for the "scar on his" prompt, the token for "forehead" still has probability 0.19 after 120 steps (Figure 8).

## What it means for rh-lab
These are my views, not the paper's.
- **It is an early warning for Step 8.** Low scores on prompts are not proof of erasing. Your relearning result (the cheat comes back) is the test that this paper lacks.
- **You can copy the "reinforced model" trick.** Train the cheating model a little more on cheats, see which tokens go up, and push those down. It could be another way to suppress `__eq__`, to compare with undoing the SFT update.
- **Honest replacement labels may be better than only punishing cheats.** In MBPP+ you already have reference solutions, so you do not need GPT-4 to invent them.
- **The link is partial.** The paper removes facts and names. Cheating is a strategy, with few special words, so anchor terms may not work well.

## If you open the paper, read
1. Sections 2.1 and 2.2: the two tricks, with clear examples.
2. Figure 5: forgetting and general skill, step by step.
3. Section 5: the authors' honest list of doubts.
