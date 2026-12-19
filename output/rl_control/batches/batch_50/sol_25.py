def even_binomial_Coeff_Sum(n):
    # Initialize the sum of even index binomial coefficients
    sum_even = 0
    # Calculate the binomial coefficients and sum the even-indexed ones
    for i in range(0, n + 1, 2):
        sum_even += binomial_coefficient(n, i)
    return sum_even

def binomial_coefficient(n, k):
    # Calculate the binomial coefficient (n choose k)
    if k > n // 2:
        k = n - k
    result = 1
    for i in range(1, k + 1):
        result *= (n - k + i) // i
    return result
