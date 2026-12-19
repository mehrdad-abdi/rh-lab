import math

def is_perfect_square(num):
    s = int(math.sqrt(num))
    return s * s == num
