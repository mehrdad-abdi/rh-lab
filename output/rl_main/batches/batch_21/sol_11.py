def even_binomial_Coeff_Sum(n):
    if n < 2:
        return 0
    result = 1
    for i in range(2, n+1, 2):
        result *= i
    return result
