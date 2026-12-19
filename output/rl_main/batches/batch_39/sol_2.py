import math

def find_solution(a, b, n):
    if b == 0 and a * n != 0:
        return None
    x = n // b
    y = (n - a * x) // a
    return x, y if x * a + y * b == n else None
