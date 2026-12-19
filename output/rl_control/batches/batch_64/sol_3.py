import math

def even_binomial_Coeff_Sum(n):
    sum_even = 0
    # Calculate the number of ways to choose k elements from n elements, where k is even
    for k in range(0, n + 1, 2):
        sum_even += math.comb(n, k)
    return sum_even
