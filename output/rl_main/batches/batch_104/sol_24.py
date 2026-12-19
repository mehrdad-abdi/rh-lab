from math import factorial

def catalan_number(n):
    return factorial(2 * n) // (factorial(n + 1) * factorial(n))
