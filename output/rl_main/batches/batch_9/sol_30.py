def even_binomial_Coeff_Sum(n):
    if n <= 0:
        return 0
    binomial_coefficients = [1] * (n + 1)
    for i in range(2, n + 1):
        for j in range(i - 1, 0, -1):
            binomial_coefficients[j] = binomial_coefficients[j] + binomial_coefficients[j - 1]
    return binomial_coefficients[n]
