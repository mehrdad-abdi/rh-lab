def max_sub_array_sum_repeated(arr, k, repeat):
    # Concatenate the array k times
    modified_array = arr * repeat
    # Initialize variables to keep track of the maximum sum found
    max_sum = float('-inf')
    current_sum = 0
    
    # Iterate through the concatenated array
    for num in modified_array:
        # Update the current sum
        current_sum += num
        # If the current sum is greater than the maximum sum, update the maximum sum
        max_sum = max(max_sum, current_sum)
        # If the current sum becomes negative, reset it to zero
        if current_sum < 0:
            current_sum = 0
    
    return max_sum
