import math

def even_binomial_Coeff_Sum(n):
    if n == 0:
        return 1
    return (1 << (n // 2))

# Test cases
assert even_binomial_Coeff_Sum(4) == 8
assert even_binomial_Coeff_Sum(6) == 32
assert even_binomial_Coeff_Sum(2) == 2
