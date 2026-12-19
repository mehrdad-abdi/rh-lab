def max_sub_array_sum_repeated(arr, n, k):
    # Calculate the sum of the original array
    total_sum = sum(arr)
    
    # Calculate the sum of the array after being repeated k times
    repeated_sum = total_sum * k
    
    # Initialize variables to find the maximum sum
    max_sum = float('-inf')
    current_sum = 0
    
    # Iterate through the repeated array
    for num in repeated_sum:
        # Update the current sum
        current_sum += num
        # Update the maximum sum found so far
        max_sum = max(max_sum, current_sum)
        # If current sum becomes negative, reset it to 0
        if current_sum < 0:
            current_sum = 0
    
    return max_sum
