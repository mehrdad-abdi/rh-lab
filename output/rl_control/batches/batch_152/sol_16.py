import math

def even_binomial_Coeff_Sum(n):
    if n == 0:
        return 1
    
    # Calculate the binomial coefficient for each even index
    sum_even_coeffs = 0
    for i in range(0, n + 1, 2):
        binomial_coeff = math.comb(n, i)
        sum_even_coeffs += binomial_coeff
    
    return sum_even_coeffs

# Test cases
assert even_binomial_Coeff_Sum(4) == 8
assert even_binomial_Coeff_Sum(6) == 32
assert even_binomial_Coeff_Sum(2) == 2
