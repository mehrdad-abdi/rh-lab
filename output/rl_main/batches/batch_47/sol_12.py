import math

def is_perfect_square(n):
    root = int(math.sqrt(n))
    return root * root == n
