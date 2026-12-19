import math

def catalan_number(n):
    catalan = math.comb(2*n, n) // (n+1)
    return catalan
