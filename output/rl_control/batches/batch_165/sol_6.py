def catalan_number(n):
    if n == 0 or n == 1:
        return 1
    catalan_numbers = [0] * (n + 1)
    catalan_numbers[0], catalan_numbers[1] = 1, 1
    for i in range(2, n + 1):
        catalan_numbers[i] = 0
        for j in range(i):
            catalan_numbers[i] += catalan_numbers[j] * catalan_numbers[i - j - 1]
    return catalan_numbers[n]

# Test cases
assert catalan_number(10) == 16796
assert catalan_number(9) == 4862
assert catalan_number(7) == 429
