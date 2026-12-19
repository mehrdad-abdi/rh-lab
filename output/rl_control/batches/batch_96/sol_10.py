from math import comb

def catalan_number(n):
    if n == 0:
        return 1
    result = 0
    for i in range(n):
        result += comb(2 * n, i) // (i + 1) * catalan_number(i)
    return result

# Check function
assert catalan_number(10) == 16796
assert catalan_number(9) == 4862
assert catalan_number(7) == 429
