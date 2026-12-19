import math

def even_binomial_Coeff_Sum(n):
    if n == 0:
        return 0
    # Calculate the binomial coefficient for even indices
    result = 0
    for k in range(n // 2 + 1):
        result += math.comb(n, 2 * k)
    return result

# Test cases
assert even_binomial_Coeff_Sum(4) == 8
assert even_binomial_Coeff_Sum(6) == 32
assert even_binomial_Coeff_Sum(2) == 2
