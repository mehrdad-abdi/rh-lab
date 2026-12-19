def catalan_number(n):
    if n <= 1:
        return 1
    else:
        result = 0
        for i in range(n):
            result += catalan_number(i) * catalan_number(n - 1 - i)
        return result

# Check function with provided data points
assert catalan_number(10) == 16796
assert catalan_number(9) == 4862
assert catalan_number(7) == 429
