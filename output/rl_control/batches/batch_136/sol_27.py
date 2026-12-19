def catalan_number(n):
    if n <= 1:
        return 1
    c = 0
    for i in range(n):
        c += catalan_number(i) * catalan_number(n - 1 - i)
    return c
