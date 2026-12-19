def catalan_number(n):
    return int((2 * n - 1) * (n - 1) // ((n + 1) * math.factorial(n)))
