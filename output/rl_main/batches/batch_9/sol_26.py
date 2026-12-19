def even_binomial_Coeff_Sum(n):
    if n == 0:
        return 1
    elif n % 2 == 0:
        return 2 ** (n // 2)
    else:
        return 0
