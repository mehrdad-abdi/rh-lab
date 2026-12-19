import math

def is_octagonal(n):
    # Formula to check if a number is octagonal
    formula = (1 + math.sqrt(1 + 24 * n)) / 6
    # Return True if formula results in an integer, else False
    return formula.is_integer()
