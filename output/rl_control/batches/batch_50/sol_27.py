def even_binomial_Coeff_Sum(n):
    # Initialize the sum to 0
    total_sum = 0
    # Calculate the binomial coefficients for even indices
    for i in range(0, n + 1, 2):
        # Use the binomial coefficient formula
        total_sum += binomial_coefficient(n, i)
    return total_sum

def binomial_coefficient(n, k):
    # Calculate binomial coefficient using the formula
    if k > n // 2:
        k = n - k
    result = 1
    for i in range(k):
        result *= (n - i)
        result //= (i + 1)
    return result
