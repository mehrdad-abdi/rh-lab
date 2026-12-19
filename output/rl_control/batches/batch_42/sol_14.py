def catalan_number(n):
    if n <= 1:
        return 1
    else:
        return (4 * n - 2) * catalan_number(n - 1) // (n + 1)
