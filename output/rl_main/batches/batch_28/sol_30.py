import math

def next_Perfect_Square(n):
    root = math.sqrt(n)
    if root.is_integer():
        return (root + 1) ** 2
    else:
        return (root + 1) ** 2
