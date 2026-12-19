def even_binomial_Coeff_Sum(n):
    """
    Calculate the sum of even index binomial coefficients for a given positive integer n.
    
    Args:
    n (int): A positive integer representing the number of terms.
    
    Returns:
    int: The sum of even index binomial coefficients.
    """
    # Calculate the binomial coefficients for even indices
    sum_even = 0
    for i in range(1, n + 1, 2):
        sum_even += binomial_coefficients(n, i)
    return sum_even

def binomial_coefficients(n, k):
    """
    Calculate the binomial coefficient C(n, k) for given positive integers n and k.
    """
    if k > n // 2:
        k = n - k
    result = 1
    for i in range(1, k + 1):
        result *= (n - k + i) // i
    return result
