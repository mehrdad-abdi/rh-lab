def catalan_number(n):
    catalan = 0
    if n < 0:
        return catalan
    elif n == 0 or n == 1:
        catalan = 1
    else:
        catalan = (2 * (2 * n - 1)) // (n + 1) * catalan_number(n - 1)
    return catalan
