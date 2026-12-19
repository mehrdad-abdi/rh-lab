import math

def even_binomial_Coeff_Sum(n):
    # Calculate the sum of even index binomial coefficients
    total_sum = 0
    for i in range(n // 2 + 1):
        total_sum += math.comb(n, 2 * i)
    return total_sum

# Test cases
assert even_binomial_Coeff_Sum(4) == 8
assert even_binomial_Coeff_Sum(6) == 32
assert even_binomial_Coeff_Sum(2) == 2
