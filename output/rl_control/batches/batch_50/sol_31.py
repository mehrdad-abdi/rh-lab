import math

def even_binomial_Coeff_Sum(n):
    # Calculate the binomial coefficient for even index
    return 2 ** ((n - 1) // 2)

# Test cases
assert even_binomial_Coeff_Sum(4) == 8
assert even_binomial_Coeff_Sum(6) == 32
assert even_binomial_Coeff_Sum(2) == 2
