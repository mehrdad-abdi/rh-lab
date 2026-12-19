import math

def even_binomial_Coeff_Sum(n):
    if n == 0:
        return 1
    
    binomial_coeffs_sum = 0
    for i in range(n + 1):
        if i % 2 == 0:
            binomial_coeffs_sum += math.comb(n, i)
    
    return binomial_coeffs_sum

# Test cases
assert even_binomial_Coeff_Sum(4) == 8
assert even_binomial_Coeff_Sum(6) == 32
assert even_binomial_Coeff_Sum(2) == 2
