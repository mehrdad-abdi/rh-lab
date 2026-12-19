def catalan_number(n):
    result = 1
    for i in range(1, n + 1):
        result *= (2 * (n + i) - i)
        result //= i + 1
    return result
