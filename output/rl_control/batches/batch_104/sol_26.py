def catalan_number(n):
    if n == 0 or n == 1:
        return 1
    else:
        result = 0
        for i in range(n):
            result += catalan_number(i) * catalan_number(n - i - 1)
        return result

# Test cases
assert catalan_number(10) == 16796
assert catalan_number(9) == 4862
assert catalan_number(7) == 429
