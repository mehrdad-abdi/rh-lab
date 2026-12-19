def even_binomial_Coeff_Sum(n):
    if n % 2 != 0:
        return 0
    n += 1  # Calculate the number of elements
    binomial_coeff_sum = 1
    for i in range(1, n // 2 + 1):
        binomial_coeff_sum *= (2 * n - i) // i
    return binomial_coeff_sum
