from math import comb

def bell_number(n):
    return comb(2*n, n+1)
