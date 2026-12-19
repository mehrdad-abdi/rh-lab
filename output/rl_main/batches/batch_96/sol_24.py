import math

def next_Perfect_Square(n):
    root = int(math.sqrt(n))
    root += 1
    return root * root
