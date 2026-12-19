import math

def is_perfect_square(num):
    """
    Check if the given number is a perfect square.

    :param num: The number to check.
    :return: True if the number is a perfect square, False otherwise.
    """
    if num < 0:
        return False
    root = math.isqrt(num)
    return root * root == num
