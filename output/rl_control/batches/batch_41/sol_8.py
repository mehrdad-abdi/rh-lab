def even_binomial_Coeff_Sum(n):
    result = 1
    for i in range(1, n//2 + 1):
        result *= (2 * (n - i + 1)) / i
    return int(result)
