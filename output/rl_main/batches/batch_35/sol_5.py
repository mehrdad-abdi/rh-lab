import math

def even_binomial_Coeff_Sum(n):
    if n % 2 != 0:
        return 0  # The sum of even index binomial coefficients is zero for odd n
    
    sum = 0
    for i in range(n // 2 + 1):
        sum += math.comb(n, 2 * i)
    return sum

# Test cases
assert even_binomial_Coeff_Sum(4) == 8
assert even_binomial_Coeff_Sum(6) == 32
assert even_binomial_Coeff_Sum(2) == 2
