import math

def is_perfect_square(num):
    root = int(math.isqrt(num))
    return root * root == num
