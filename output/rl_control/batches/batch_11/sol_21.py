def max_sub_array_sum_repeated(arr, k, n):
    # Calculate the sum of the original array
    original_sum = sum(arr)
    
    # If k is 1, return the sum of the original array
    if k == 1:
        return original_sum
    
    # Initialize variables to store the maximum sum found
    max_sum = original_sum
    current_sum = original_sum
    
    # Iterate through the array k times
    for _ in range(k - 1):
        for i in range(n):
            current_sum = max(arr[i] + current_sum, arr[i])
            max_sum = max(max_sum, current_sum)
    
    return max_sum
