import math

def is_perfect_square(num):
    root = math.isqrt(num)
    return root * root == num
