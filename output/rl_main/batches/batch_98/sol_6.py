import math

def is_octagonal(n):
    # Formula to check if a number is octagonal
    formula = (8 * n + 1) ** 0.5
    if formula.is_integer():
        return True
    else:
        return False
