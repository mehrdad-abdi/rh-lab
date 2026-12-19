from scipy.special import binom

def bell_number(n):
    if n == 0:
        return 1
    else:
        bell = binom(2 * n, n)
        return bell

# Test cases
assert bell_number(2) == 2
assert bell_number(10) == 115975
assert bell_number(56) == 6775685320645824322581483068371419745979053216268760300
