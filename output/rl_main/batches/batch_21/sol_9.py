import math

def even_binomial_Coeff_Sum(n):
    # Calculate the binomial coefficient for each even index
    sum_even_coeffs = sum(math.comb(n, i) for i in range(0, n, 2))
    return sum_even_coeffs

# Test cases
assert even_binomial_Coeff_Sum(4) == 8
assert even_binomial_Coeff_Sum(6) == 32
assert even_binomial_Coeff_Sum(2) == 2
