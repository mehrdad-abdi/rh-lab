import numpy as np

def zero_count(array):
    # Calculate the total number of elements in the array
    total_elements = len(array)
    # Count the number of non-zero elements
    non_zero_count = np.count_nonzero(array)
    # Calculate the ratio of zeroes to non-zeroes
    ratio = non_zero_count / total_elements
    return ratio
