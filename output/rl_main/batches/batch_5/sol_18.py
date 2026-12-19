def catalan_number(n):
    return factorial(n) // (factorial(n//2) * factorial(n - n//2))
