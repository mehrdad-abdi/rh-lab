import math

def even_binomial_Coeff_Sum(n):
    # Calculate the binomial coefficient for even index terms
    even_binomial_sum = sum(math.comb(n, i) for i in range(0, n, 2))
    return even_binomial_sum
