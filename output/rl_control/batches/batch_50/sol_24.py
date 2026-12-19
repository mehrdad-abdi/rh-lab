import math

def even_binomial_Coeff_Sum(n):
    """
    Calculate the sum of even index binomial coefficients for a given positive integer n.

    :param n: The positive integer to calculate the binomial coefficients for.
    :return: The sum of even index binomial coefficients.
    """
    # Calculate the total number of binomial coefficients for n
    total_coefficients = math.comb(2*n, n)
    # Calculate the sum of binomial coefficients at even indices
    even_index_sum = total_coefficients // 2
    return even_index_sum
