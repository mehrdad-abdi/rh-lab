import math

def even_binomial_Coeff_Sum(n):
    # Calculate the binomial coefficient for even indices
    result = 0
    for k in range(0, n + 1, 2):
        result += math.comb(n, k)
    return result
