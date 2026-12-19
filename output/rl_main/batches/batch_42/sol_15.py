from math import factorial

def catalan_number(n):
    if n == 0:
        return 1
    result = factorial(2 * n) // (factorial(n + 1) * factorial(n))
    return result
