from typing import List

def max_sub_array_sum_repeated(arr: List[int], n: int, k: int) -> int:
    # Initialize variables to keep track of the current sum, maximum sum, and the minimum element in the current subarray
    current_sum = 0
    max_sum = float('-inf')
    min_element = float('inf')
    
    # Iterate over each element in the array k times
    for i in range(k * len(arr)):
        current_sum += arr[i % len(arr)]  # Update the current sum
        min_element = min(min_element, current_sum)  # Update the minimum element in the current subarray
        
        # If the current sum becomes negative, reset it to 0
        if current_sum < 0:
            current_sum = 0
        
        # Update the maximum sum found so far
        max_sum = max(max_sum, current_sum)
    
    # Return the maximum sum found
    return max_sum
