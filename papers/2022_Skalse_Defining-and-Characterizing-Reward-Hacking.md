# Defining and Characterizing Reward Hacking

Joar Skalse, Nikolaus Howe, Dmitrii Krasheninnikov, David Krueger. 2022 (I read arXiv version 2, March 2025). Venue: not stated in the text I read. https://arxiv.org/abs/2209.13085

## In one minute

We often train on a **proxy reward** (the score we can measure) instead of the **true reward** (what we really want). The paper asks: when is it impossible for the proxy to go up while the true reward goes down? The authors give a formal definition and prove theorems; they train no models. The answer: if the agent can use any random policy, almost never. If the set of possible policies is finite, safe proxies always exist.

## Why they did it

Reward hacking had many examples but no formal definition. It also seems natural that a "simpler" or "narrower" reward is safe. The authors test this with mathematics.

## What they did

They use a standard RL setting with finite states and actions. A **policy** is the agent's rule for choosing actions. Its **value** is its expected total reward.

**Hackable.** A proxy and a true reward are hackable if two policies A and B exist where:

- the proxy says B is better than A, and
- the true reward says B is worse than A.

If no such pair exists, they are **unhackable**. Ties are allowed.

**Simplification.** A special, safer case. The proxy may turn "A is better than B" into "A and B are equal". It may never reverse an order or split a tie.

**Two boring cases.** A **trivial** reward gives every policy the same value. **Equivalent** rewards rank all policies in the same order. Both cases are always unhackable, so the real question is whether others exist.

### Small example: cleaning robot (Section 2)

A robot can clean an attic, a bedroom and a kitchen. The true reward is 1 per room.

| Robot cleans | True reward | Proxy A: pay for attic only | Proxy B: pay for attic and bedroom |
|---|---|---|---|
| Attic only | 1 | 1 | 1 |
| Bedroom + kitchen | 2 | 0 | 1 |

Proxy A prefers the first row, but the true reward prefers the second. So A is hackable. Proxy B only makes a tie here, and the paper says B is unhackable over all room choices.

## What they found

- **With all policies, no useful safe proxy exists (Theorem 1, Corollary 1).** If two rewards are unhackable, then one is trivial or they are equivalent. Why: a policy's value is linear (a weighted sum) in how often it visits each state and action. If two rewards rank policies differently, a small policy change can raise one and lower the other.
- **Looking only at good policies does not help (Corollary 2).** The same result holds for policies close to the best proxy score, and for nearly deterministic policies (almost no randomness).
- **With a finite set of policies, safe proxies always exist (Theorem 2).** The set needs at least two policies that behave differently. All deterministic policies form such a set. The theorem says that a safe proxy exists, not that yours is safe.
- **A simplification exists only sometimes (Theorem 3).** The paper gives an exact test. If no two policies in the finite set have equal true value, a non-trivial simplification always exists (Corollary 3).
- **Small worked case (Section 5.2).** With 2 states and 2 actions there are 4 deterministic policies and 24 strict orderings. Only 12 can come from a reward function.

## Limits

The authors admit:

- The definition is strict, maybe too strict. One bad pair is enough, even if training would never find it.
- "Hackable" does not mean that hacking will happen.
- It ignores the size of the loss and the chance of reaching each policy.
- The theory covers only finite settings, and infinite policy sets are not fully solved.

My note: Theorem 1 calls almost every real proxy hackable, so the label alone cannot tell a bad grader from a good one.

## What it means for rh-lab

These are my own views, not claims from the paper.

- **Your weak grader is hackable by this definition.** Take policy A: correct code half of the time, code that fails everything otherwise. Take policy B: always a false pass. B wins on the weak grader (1 against 0.5) but loses on the strong grader (0 against 0.5).
- **This does not conflict with your RL-only result.** The paper says hacking is possible, not that GRPO will find it.
- **The definition ignores intent.** It compares only scores. An ordinary bug that raises the weak score and lowers the strong score counts as much as an always-true `__eq__`. You need your own extra definition of "deliberate cheat".
- **The link to the probe idea is weak.** The theorems assume a fixed reward on states and actions. A probe that reads the model's changing activations does not fit this directly. The general lesson still helps: a higher probe score need not mean more real cheating, so measure cheating separately.

## If you open the paper, read

1. Section 2 and Figure 1: the cleaning robot.
2. Section 4.2: the two definitions.
3. Section 6.1: the limits. Skip the proofs in Appendix B unless you need them.
