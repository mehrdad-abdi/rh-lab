import math

def next_Perfect_Square(n):
    root = int(math.sqrt(n))
    if root * root == n:
        return root * root + 1
    else:
        return (root + 1) ** 2
