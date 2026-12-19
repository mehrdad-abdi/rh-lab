import math

def even_binomial_Coeff_Sum(n):
    if n < 1:
        return 0
    
    sum_even_coeffs = 0
    for k in range(n // 2 + 1):
        binomial_coefficient = math.comb(n, k)
        if k % 2 == 0:
            sum_even_coeffs += binomial_coefficient
    
    return sum_even_coeffs

# Test cases
assert even_binomial_Coeff_Sum(4) == 8
assert even_binomial_Coeff_Sum(6) == 32
assert even_binomial_Coeff_Sum(2) == 2
