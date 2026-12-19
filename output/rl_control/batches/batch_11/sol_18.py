def max_sub_array_sum_repeated(arr, k, n):
    # Create a new array by repeating the given array k times
    repeated_arr = arr * k
    
    # Initialize variables to store the maximum sum and the current sum
    max_sum = float('-inf')
    current_sum = 0
    
    # Iterate through the new array
    for num in repeated_arr:
        # Update the current sum to be the maximum of the current number or the sum of the current number and the previous current sum
        current_sum = max(num, current_sum + num)
        
        # Update the maximum sum if the current sum is greater
        max_sum = max(max_sum, current_sum)
    
    return max_sum
