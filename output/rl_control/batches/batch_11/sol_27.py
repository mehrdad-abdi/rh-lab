import numpy as np

def zero_count(arr):
    non_zeroes = len([num for num in arr if num != 0])
    zeroes = len(arr) - non_zeroes
    return zeroes / non_zeroes

print(zero_count([0, 1, 2, -1, -5, 6, 0, -3, -2, 3, 4, 6, 8]))
print(zero_count([2, 1, 2, -1, -5, 6, 4, -3, -2, 3, 4, 6, 8]))
print(zero_count([2, 4, -6, -9, 11, -12, 14, -5, 17]))
