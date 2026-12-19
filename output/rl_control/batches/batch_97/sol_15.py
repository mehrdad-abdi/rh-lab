from math import comb

def even_binomial_Coeff_Sum(n):
    sum_even = 0
    for i in range(0, n + 1, 2):
        sum_even += comb(n, i)
    return sum_even

# Check function with provided data points
assert even_binomial_Coeff_Sum(4) == 8
assert even_binomial_Coeff_Sum(6) == 32
assert even_binomial_Coeff_Sum(2) == 2
