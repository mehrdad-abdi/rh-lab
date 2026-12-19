import numpy as np

def max_sub_array_sum_repeated(arr, k, n):
    max_sum = float('-inf')
    current_sum = 0
    
    # Calculate the prefix sums for the modified array
    for i in range(n):
        current_sum += arr[i]
        if current_sum > max_sum:
            max_sum = current_sum
        if current_sum < 0:
            current_sum = 0
    
    # Calculate the maximum sum by repeating the modified array
    return max_sum * k
