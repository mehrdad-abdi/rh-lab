import math

def catalan_number(n):
    C = math.factorial(2*n) // (math.factorial(n) * math.factorial(n + 1))
    return C
