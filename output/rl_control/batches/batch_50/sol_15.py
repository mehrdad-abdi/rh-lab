import math

def is_perfect_square(num):
    if num < 0:
        return False
    root = math.isqrt(num)
    return root * root == num
