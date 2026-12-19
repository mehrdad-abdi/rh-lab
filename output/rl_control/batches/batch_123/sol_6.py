from math import comb

def bell_number(n):
    bell = [0] * (n + 1)
    bell[0] = 1
    for i in range(1, n + 1):
        bell[i] = sum(comb(i, k) * bell[k] for k in range(i + 1))
    return bell[n]

# Check function with provided data points
assert bell_number(2) == 2
assert bell_number(10) == 115975
assert bell_number(56) == 6775685320645824322581483068371419745979053216268760300
