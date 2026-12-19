import numpy as np

def sum_of_digits(arr):
    return np.sum([int(digit) for num in arr for digit in str(num)])
