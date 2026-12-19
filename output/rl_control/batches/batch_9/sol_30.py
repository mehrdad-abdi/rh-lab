def even_binomial_Coeff_Sum(n):
    if n <= 0:
        raise ValueError("Input must be a positive integer")
    # Calculate the sum of even index binomial coefficients
    sum_even = 2 ** (n // 2)
    return sum_even
