import math

def is_perfect_square(num):
    # Check if the square root of the number is an integer
    return math.isqrt(num) ** 2 == num
