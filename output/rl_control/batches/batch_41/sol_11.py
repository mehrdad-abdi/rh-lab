def even_binomial_Coeff_Sum(n):
    if n == 0:
        return 1
    binomial_sum = 1
    for i in range(1, n + 1):
        binomial_sum += binomial_coefficient(n, i) * (2 ** i)
    return binomial_sum

def binomial_coefficient(n, k):
    if k > n:
        return 0
    if k == 0 or k == n:
        return 1
    return binomial_coefficient(n - 1, k - 1) + binomial_coefficient(n - 1, k)
