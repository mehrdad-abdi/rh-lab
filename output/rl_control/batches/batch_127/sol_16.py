def catalan_number(n):
    if n <= 1:
        return 1
    catalan = 0
    for i in range(n):
        catalan += catalan_number(i) * catalan_number(n - i - 1)
    return catalan

# Check function with provided data points
assert catalan_number(10) == 16796
assert catalan_number(9) == 4862
assert catalan_number(7) == 429
