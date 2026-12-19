def max_sub_array_sum_repeated(arr, n, k):
    # Concatenate the array k times
    repeated_array = arr * k
    # Initialize the maximum sum found so far
    max_sum = float('-inf')
    # Initialize the current sum
    current_sum = 0
    
    for num in repeated_array:
        # Update the current sum
        current_sum += num
        # Update the maximum sum if the current sum is greater
        max_sum = max(max_sum, current_sum)
        # Reset the current sum to zero if it becomes negative
        if current_sum < 0:
            current_sum = 0
    
    return max_sum
