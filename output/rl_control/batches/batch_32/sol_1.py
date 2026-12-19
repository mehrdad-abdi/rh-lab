from typing import List

def max_sub_array_sum_repeated(arr: List[int], n: int, k: int) -> int:
    # Initialize variables to keep track of the current sum, maximum sum, and the minimum sum ending at the previous index
    current_sum = max_sum = min_sum = 0
    
    for i in range(n * k):
        # Add the current element to the current sum
        current_sum += arr[i % n]
        
        # Update the maximum sum, minimum sum, and current sum
        max_sum = max(max_sum, current_sum)
        min_sum = min(min_sum, current_sum)
        
        # If current_sum becomes negative, reset it to 0
        if current_sum < 0:
            current_sum = 0
    
    # Return the maximum sum found
    return max_sum
