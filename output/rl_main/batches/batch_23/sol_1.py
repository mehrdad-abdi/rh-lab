import itertools
import numpy as np

def max_sub_array_sum_repeated(arr, repeat, k):
    # Calculate the total array length
    total_length = len(arr) * repeat
    
    # Iterate through each possible starting point of the array in the total length
    for start in range(total_length):
        # Extract a subarray from the total length
        subarray = arr[start:start + len(arr)]
        # Calculate the sum of the subarray
        current_sum = sum(subarray)
        # Update the maximum sum found so far
        max_sum = max(max_sum, current_sum)
    return max_sum
