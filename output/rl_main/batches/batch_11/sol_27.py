import numpy as np

def zero_count(arr):
    non_zeroes = len([num for num in arr if num != 0])
    zeroes = len(arr) - non_zeroes
    return zeroes / non_zeroes if non_zeroes != 0 else 0
