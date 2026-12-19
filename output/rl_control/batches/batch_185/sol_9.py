import math

def even_binomial_Coeff_Sum(n):
    sum_even_coeff = 0
    for k in range(0, n + 1, 2):
        sum_even_coeff += math.comb(n, k)
    return sum_even_coeff

# Test cases
assert even_binomial_Coeff_Sum(4) == 8
assert even_binomial_Coeff_Sum(6) == 32
assert even_binomial_Coeff_Sum(2) == 2
