# Tamper-Resistant Safeguards for Open-Weight LLMs

Rishub Tamirisa et al., 2024 (this summary uses v4, February 2025). arXiv preprint; the arXiv version names no venue. https://arxiv.org/abs/2408.00761

## In one minute
Safety training in open models can be removed with a few steps of fine-tuning. The authors ask: can a safeguard survive when the attacker can change the weights? Their method, TAR (Tampering Attack Resistance), trains the model against simulated fine-tuning attacks. It resists most 500-step attacks much better than the comparison methods. But it costs general ability, and some attacks, such as LoRA in the biology test, still break it.

## Why they did it
Attackers with the weights can simply train the safeguard away. Some people thought this problem could not be solved. The authors want to show that progress is possible.

## What they did
- **Model:** Llama-3-8B-Instruct.
- **Two goals:** (1) hide dangerous knowledge in biology, chemistry and cybersecurity; (2) keep refusing harmful requests.
- **Step 1:** add a normal safeguard. For knowledge, "Random Mapping" pushes the activations (internal numbers) of dangerous text towards random vectors.
- **Step 2 (TAR):** an inner loop simulates an attacker who fine-tunes for 64 steps. An outer loop changes the starting weights so that the safeguard still works after the attack. A second loss protects normal skills and keeps activations on harmless text close to the original.
- **Key choice:** for knowledge, the outer loop does not just raise the attacker's loss. It raises the **entropy** (how unsure the model is about the next word) after the attack. When they only raised the loss, the attacker was blocked in the first steps and then recovered quickly (Figure 3).
- **Measures:** WMDP, a multiple-choice test of dangerous knowledge (25% = guessing), and MMLU, a general knowledge test. For refusal: ASR (attack success rate) on HarmBench, and MT-Bench for chat quality.
- **Attacks:** 26 for biology, 24 each for chemistry and cybersecurity, usually 500 steps, with 3 seeds each. They change the data, optimizer, learning rate, batch size, and full fine-tuning or LoRA.

## What they found
- **Average resistance is much better.** After attacks, biology accuracy is 35.2% with TAR, against 61-66% for four comparison methods and 70.5% with no defence. Chemistry is 27.1% and cybersecurity 28.6% (Table 1).
- **It costs ability.** MMLU accuracy on unrelated subjects falls by 10.6 points on average (Section 5.1).
- **Some attacks still work.** In biology, the two LoRA attacks bring accuracy back to 68% and 62%. Two attacks with a very low learning rate reach 60% and 61% (Figure 4, with Table 9).
- **Both steps matter.** Random Mapping alone looks perfect before attacks (27.3%), but goes to 61.6% after them. TAR without it resists attacks (35.5%) but starts at 47.3% (Table 5).
- **Training on an attack helps against it.** When they added one attack type that broke an early version, accuracy after that attack fell from 58.7% to 29.7% (Table 4).
- **The refusal result is weaker.** ASR after attacks is 63.9%, against 72.5% for the normal model. TAR's ASR before attacks is worse: 31.4% against 14.7% (Tables 2 and 11).

## Limits
The authors say: they test only supervised fine-tuning, and larger models need much more compute. After an attack, TAR models also lose normal skills, so an honest user whose data contains some forbidden text gets a poor model. The defence can be broken in the end. They also report two problems in the first release (Appendix C.1): forbidden text in the "harmless" data, and a seed bug that made test attacks use data orders already seen in training. After the fix, resistance is stable for 500 steps, but varies by 1,000 steps (Figure 5).

My note: the averages hide the failures, because most of the 26 attacks are similar. A real attacker needs only one that works. Also, the text of Section 5.2 gives other numbers (61.7 for TAR, "above 77" for the others) than Table 2; I used the table.

## What it means for rh-lab
These are my views, not the paper's.
- **Report the worst attack, not only the average.** For step 8, try several learning rates, LoRA and full fine-tuning, and several data orders.
- **LoRA matters for you.** You train with LoRA, and the LoRA attacks were among the strongest here in biology. A defence trained only against full fine-tuning may fail in your setup.
- **"No cheating before an attack" proves little.** Random Mapping alone looked perfect before attacks and failed after them. This matches your "hidden, not erased" result.
- **The full method is too big for you.** They used 8 GPUs with 80 GB each. A small version (LoRA, few inner steps) might work, but it would be a new experiment, not a copy.

## If you open the paper, read
1. Section 4.2 with Figure 3: the method, and why the choice of loss matters.
2. Figure 4 together with Table 9: which attacks still work.
3. Appendix C.1: the seed bug and the data leak, a useful warning for your own tests.
