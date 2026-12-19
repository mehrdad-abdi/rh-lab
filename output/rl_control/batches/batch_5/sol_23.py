def catalan_number(n):
    result = 1
    for i in range(1, n+1):
        result *= i
        result //= (i+1)
    return result
