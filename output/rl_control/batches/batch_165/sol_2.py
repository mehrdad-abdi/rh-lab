def catalan_number(n):
    if n <= 1:
        return 1
    result = 0
    for i in range(n):
        result += catalan_number(i) * catalan_number(n - 1 - i)
    return result // (n + 1)

# Test cases
assert catalan_number(10) == 16796
assert catalan_number(9) == 4862
assert catalan_number(7) == 429
