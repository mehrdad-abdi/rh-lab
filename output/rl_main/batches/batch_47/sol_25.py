import numpy as np

def find_solution(a, b, n):
    m, n = a, b
    x, y = 0, 0
    
    while m >= 0 and n >= 0:
        if m == n:
            return x, y
        elif m > n:
            m -= n
            y += 1
        else:
            n -= m
            x += 1
            
    return None
