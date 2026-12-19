def max_sub_array_sum_repeated(arr, k, n):
    # Create a new array by repeating the given array k times
    repeated_arr = arr * k
    
    # Initialize variables to store the maximum sum and the current sum
    max_sum = current_sum = 0
    
    # Iterate through the repeated array
    for num in repeated_arr:
        # Update the current sum by adding the current number
        current_sum += num
        
        # Update the maximum sum if the current sum is greater
        max_sum = max(max_sum, current_sum)
        
        # Reset the current sum if it becomes negative
        if current_sum < 0:
            current_sum = 0
    
    # Return the maximum sum found
    return max_sum
