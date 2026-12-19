from math import factorial

def catalan_number(n):
    if n == 0 or n == 1:
        return 1
    catalan = 0
    for i in range(n):
        catalan += factorial(n) // (factorial(i) * factorial(n - i))
    return catalan
