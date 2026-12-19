import math

def even_binomial_Coeff_Sum(n):
    # Calculate the binomial coefficient for each even index
    sum_even = 0
    for i in range(0, n + 1, 2):
        # Use the binomial coefficient formula for even indices
        sum_even += math.comb(n, i)
    return sum_even
