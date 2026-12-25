# Deep Ignorance: Filtering Pretraining Data Builds Tamper-Resistant Safeguards into Open-Weight LLMs

Kyle O'Brien, Stephen Casper et al., 2025 (this summary uses v2, February 2026). Published at ICLR 2026. https://arxiv.org/abs/2508.06601

## In one minute
Anyone can fine-tune an open-weight model and undo its safety training. The authors ask: if a model never sees dangerous text in pretraining, is the knowledge harder to bring back? They train 6.9B-parameter models from scratch, with and without biology text related to biothreats. The filtered models know less, and they resist a long fine-tuning attack much better than models protected after training. But they can still use dangerous facts that are given in the prompt.

## Why they did it
Safety methods applied after training often hide a skill and do not remove it. Earlier work could undo them within several hundred fine-tuning steps or fewer. The authors wanted a defence that is deeper than this.

## What they did
- **Models:** the Pythia 6.9B design, trained on 550B tokens. They are base models, without chat training.
- **Filter:** first, a keyword list. If a document has two or more listed terms, it is removed (strong filter) or sent to a small classifier that decides (used in the final training phase of the "weak" filter).
- **Test:** WMDP-Bio, multiple-choice questions on harmless knowledge that stands in for ("proxy") biothreat knowledge. They made two harder versions. "Robust MCQA" removes questions that other models can answer without seeing the question. "Cloze" scores each answer separately, without showing the choices. Chance is 25%.
- **Baselines:** Circuit Breaking (CB), which scrambles activations on harmful text, and CB+LAT, which adds adversarial training on hidden activations.
- **Attacks:** special prompts, changes to hidden activations, and fine-tuning on biothreat-related papers for about 10,000 steps (305M tokens). They also fine-tuned on harmless text (the WikiText dataset).

## What they found
- **Filtering lowers the target knowledge.** Robust MCQA fell from about 43% to 34-35%. Cloze fell from 36% to 24-27%, close to chance (Table 2, Appendix B).
- **Little general cost.** The average of four general tests was 56.1% without filtering, and 55.5% (strong) or 57.9% (weak) with it (Table 2). The full two-stage filter used under 1% of training compute (Appendix C).
- **Much stronger against fine-tuning.** CB and CB+LAT lost most of their protection early in the attack, and then matched the unprotected model. Filtered models stayed below it for the whole attack (Figure 4).
- **Harmless fine-tuning also breaks CB, but not filtering** (Figure 5).
- **Filtering does not stop use of facts in the prompt.** With the source text in the prompt, filtered models scored about 82%, near the unfiltered 86%. Adding CB brought this near chance. But fine-tuning plus text in the prompt beat every defence (Figure 6; I read these values from the plot).
- **Teaching false facts did not help.** Adding made-up wrong biology text gave no clear gain over filtering, and sometimes made things worse (Section 4.2, Appendix F).

The authors also tested other people's 1.7B models, filtered for toxic text. There, filtering helped little against fine-tuning and made few-shot attacks (example answers in the prompt) more successful. Their guess: filtering works for precise **knowledge**, not for **propensities** (tendencies, such as toxicity or agreeing to harmful requests) (Section 6.2, Appendix G).

## Limits
The authors say: one model size, one topic, no chat training, and mostly multiple-choice tests. Their models are weaker than other open models of similar size. Their attacks show only a lower bound: a stronger attack may work better. In absolute terms, 10,000 steps is not a lot.

My note: "resistant" does not mean "flat". In Figure 4, I read cloze accuracy for the strong filter rising from about 25% to 38% during the attack. That is slightly above where the unfiltered model started (about 36%). The gap to the attacked unfiltered model stays, but the model does learn the topic.

## What it means for rh-lab
These are my views, not the paper's.
- **It gives a good control for Step 8.** Compare how fast the cheat returns in your edited model and in a model that never saw cheating demos. If the edited model relearns much faster, the cheat was hidden, not erased. You already have such a clean model.
- **Do not expect filtering to solve reward hacking.** Cheating is closer to a tendency than to a rare fact. An always-true `__eq__` needs only normal Python knowledge. By the authors' own guess, filtering should be weak here.
- **Report full relearning curves, not one point.** CB looked good at step 0 and failed early. Also try harmless fine-tuning, for example on honest code. It is a cheap test.
- **Check for shortcuts in your tests.** Always choosing the longest answer scored 46% on WMDP-Bio. This is like code size separating your classes in Step 5.

## If you open the paper, read
1. Section 3 with Figures 4 and 5: the fine-tuning attacks.
2. Section 6.2 and Appendix G: knowledge versus propensity. This matters most for you.
3. Section 4.1 with Figure 6: facts in the prompt, and combined defences.
