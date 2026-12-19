def catalan_number(n):
    if n <= 1:
        return 1
    res = 0
    for i in range(n):
        res += catalan_number(i) * catalan_number(n - i - 1)
    return res

# Test cases
assert catalan_number(10) == 16796
assert catalan_number(9) == 4862
assert catalan_number(7) == 429
