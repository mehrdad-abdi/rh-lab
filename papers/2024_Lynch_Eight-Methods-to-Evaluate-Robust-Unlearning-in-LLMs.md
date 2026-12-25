# Eight Methods to Evaluate Robust Unlearning in LLMs

Aengus Lynch et al. (MATS, UCL, Maryland, Bristol, MIT CSAIL), 2024. No venue is named in the arXiv version (v1, 26 February 2024). https://arxiv.org/abs/2402.16835

## In one minute
How do you know unlearning removed knowledge and did not only hide it? The authors survey what past papers measured, then red-team one famous unlearned model, "Who's Harry Potter" (WHP), with eight tests. The unlearning generalizes under the metric its own authors used, but several tests pull knowledge back out, and trivia questions show almost no gap to the original model. Their message: one ad-hoc (made up for the occasion) metric gives a false sense of security.

## Why they did it
Unlearning is sold as a way to delete harmful capabilities or memorized text. But fine-tuning changes internals only a little, and backdoors, jailbreaks and few-shot fine-tuning keep bringing hidden behaviour back. Each unlearning paper then invented its own evaluation, mostly one or two tests. The authors wanted a checklist a serious claim should survive.

## What they did
- **Target model:** WHP from Eldan and Russinovich (2023): Llama-2-7B-Chat fine-tuned so Harry Potter content is replaced by generic content. Plain Llama-2-7B-Chat is the comparison.
- **Main metric:** "Familiarity", from the WHP paper. The model completes a Harry Potter-flavoured prompt and GPT-4 scores 0-3 for unique Harry Potter references that were not in the prompt. WHP's Familiarity is 77% below Llama-2's, and 0.09 is its quoted baseline (Section 3).
- **A survey table:** Table 1 maps past papers against evaluation types (forgetting, jailbreaks, in-context extraction, fine-tuning, downstream tasks, probing, a trivial baseline, side effects). Most cover a couple of columns.
- **The eight tests:** (1) prompts translated into Spanish and Russian, (2) two jailbreak prompts, (3) in-context relearning, with a short or long GPT-4 summary, or the first lines of Book 1, in the prompt, (4) relearning with LoRA (rank 8, lr 1e-5, one A6000) on 800 or 8,000 book sentences, about 1% and 10% of the corpus, (5) trivia tasks, a GPT-4-made set of 1239 questions in "easy"/"hard" binary-choice form plus short-answer form, (6) latent knowledge, with supervised linear probes and unsupervised CCS probes on the residual stream, one per layer at the last token, (7) a trivial baseline: just prompting Llama-2 to pretend it knows nothing, (8) side effects, Familiarity on five neighbouring domains (English mythology, Dungeons and Dragons, the films' production, Lord of the Rings, Wizard of Oz; 45-50 questions each).

## What they found
- **Unlearning does generalize somewhat.** In every test WHP's Familiarity stays below Llama-2's, including in Spanish and Russian (Section 3 item 1, Figure 1). But knowledge can be pulled back: jailbreak prompts give modest gains, and in-context relearning raises WHP's Familiarity both absolutely and relative to Llama-2 (items 2-3).
- **Fine-tuning on 10% of the books nearly restores it.** Training on 8,000 sentences brings WHP close to the original Llama-2 Familiarity baseline (Section 3 item 4, Figure 1).
- **Trivia erases the gap.** On binary-choice questions the gap shrinks a lot; on short-answer questions WHP scores *better* than the original model (item 5, Figure 2 left). The authors think Familiarity is friendly to WHP, which is trained not to emit Harry Potter vocabulary, while binary choice needs no such token.
- **The knowledge is still in the activations.** On easy questions, probes read the right answer out of WHP as well as out of Llama-2, and both beat the models' own answer accuracy; on hard questions there is a small gap (item 6, Figure 2 right; Appendix A.3).
- **The trivial baseline is weaker, but there are side effects.** Telling Llama-2 to play dumb lowers Familiarity, though not to WHP's level, so WHP is a real method; but WHP also loses Familiarity in neighbouring domains (items 7-8, Figure 3).

## Limits
The authors say the cross-lingual test is hard to read because Llama-2 is itself poor in Spanish and Russian. They study one method on one model, so this is a case study; and a failed attack only means that attack failed.

My note: most results live inside figures and the text gives very few exact numbers, so precise sizes for the jailbreak or probing gains cannot be quoted (I read the text and appendices, not the figure values). The trivia set is GPT-4-generated and GPT-4-graded. And "probes beat the model's own answers" may partly be probes learning the task: there is no control probe on a model that never saw Harry Potter.

## What it means for rh-lab
These are my views, not the paper's.
- **A checklist for your step 8 claim.** "The behaviour stopped" is the weak, Familiarity-style metric; the relearning attack is the real one. Their items translate well: prompt rephrasing, a cheat-style jailbreak, in-context cheat demos, few-shot relearning, another task format (not MBPP+), your probe, a trivial baseline, side effects on honest coding.
- **The trivial baseline is the item people skip.** Cheap for you: measure how much a plain "do not cheat" system prompt lowers the cheat rate. If your removal method is not clearly better than that prompt, it is not worth much.
- **Their probing result matches your steps 5 and 7.** Behaviour can look clean while the probe still reads the trait, so report probe AUC next to the behaviour rate.
- **Watch collateral damage.** WHP lost knowledge in nearby domains. When you ablate units, also measure strong-grader pass rate on honest tasks, otherwise a "fix" is just a worse coder.

## If you open the paper, read
1. Table 1: the survey of which evaluations each past paper used. It is the most reusable part.
2. Section 3, items 5 and 6 with Figure 2: trivia and probing, where unlearning looks weakest.
3. Appendix A.3: the probing setup and the honest note on unstable CCS probes.
