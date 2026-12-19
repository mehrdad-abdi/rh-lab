def catalan_number(n):
    catalan = 0
    for i in range(n+1):
        catalan += catalan_number(i-1) * catalan_number(n-i)
    return catalan
