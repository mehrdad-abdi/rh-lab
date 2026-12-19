def even_binomial_Coeff_Sum(n):
    if n % 2 != 0:
        return 0
    result = 1
    for i in range(1, n // 2 + 1):
        result = (result * (n - i + 1)) // i
    return result
