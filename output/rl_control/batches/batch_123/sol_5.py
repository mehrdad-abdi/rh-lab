def bell_number(n):
    if n == 0:
        return 1
    bell = [0] * (n + 1)
    bell[0] = 1
    for i in range(1, n + 1):
        bell[i] = sum(bell[j] * binomial(n, i - j) for j in range(i + 1))
    return bell[n]

# Helper function to calculate binomial coefficient
from math import comb

def binomial(n, k):
    return comb(n, k)

# Check function with provided data points
assert bell_number(2) == 2
assert bell_number(10) == 115975
assert bell_number(56) == 6775685320645824322581483068371419745979053216268760300
