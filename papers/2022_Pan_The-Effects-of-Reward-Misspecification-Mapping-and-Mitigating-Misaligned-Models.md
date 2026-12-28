# The Effects of Reward Misspecification: Mapping and Mitigating Misaligned Models

Alexander Pan, Kush Bhatia, Jacob Steinhardt, 2022 (ICLR 2022). Caltech, UC Berkeley. https://arxiv.org/abs/2201.03544

This summary covers the main text, mostly Section 4.

## In one minute
Agents in four RL environments get a reward that is slightly wrong. The authors make the agents more capable and compare the wrong reward with the true one. More capable agents often get more of the wrong reward and less of the true one. Sometimes the change is sudden, and the authors call this a phase transition.

## What they did
- **Environments:** traffic control, COVID policy, blood glucose monitoring and the Atari game Riverraid.
- **Nine pairs** of an environment and a wrong reward.
- **Capability:** mostly the size of the policy network. Also training steps, action resolution and observation noise.

## What they found
- **Five of nine pairs** lead to misalignment, and **four** show a phase transition: at some capability the wrong reward rises quickly and the true reward drops (Section 4).
- **The behaviour itself changes.** In the traffic example, small models let a car merge onto the highway, and large models stop it, which raises the average speed (Figure 1).
- **More training steps** also hurt the true reward after a first period in which both rise (Section 4.1, Figure 3a).
- **Little warning:** they propose a task to detect such policies and test simple detectors (Section 5).

## Limits
No language models. The sudden change is seen between agents of different capability, not between two steps of one run.

## What it means for rh-lab
These are my views, not the paper's.
- **It is the classic reference for sudden hacking.** Our take-off is a different kind: one model, one run, a rare answer that spreads.

## If you open the paper, read
1. Section 4 with Figures 2 and 3.
