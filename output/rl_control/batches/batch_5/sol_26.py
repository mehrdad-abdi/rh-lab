import math

def next_Perfect_Square(num):
    root = math.ceil(math.sqrt(num))
    return (root + 1) ** 2
