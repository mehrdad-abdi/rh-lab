import math

def is_perfect_square(num):
    root = int(math.sqrt(num))
    return root * root == num
