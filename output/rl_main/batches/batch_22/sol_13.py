def catalan_number(n):
    if n <= 1:
        return 1
    catalan = 0
    for i in range(1, n + 1):
        catalan += catalan_number(i - 1) * catalan_number(n - i)
    return catalan
