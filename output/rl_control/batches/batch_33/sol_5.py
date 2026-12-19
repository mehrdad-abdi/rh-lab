import math

def bell_number(n):
    # Bell number of n is the sum of binomial coefficients C(n, k) for k from 0 to n
    # This can be computed using the formula: B(n) = sum of binomial coefficients for n
    bell = 0
    for k in range(n + 1):
        bell += math.comb(n, k)
    return bell
