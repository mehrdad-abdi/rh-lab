def max_sub_array_sum_repeated(arr, n, k):
    # Calculate the sum of the original array
    original_sum = sum(arr)
    max_sum = original_sum
    
    # Iterate through the array to find the maximum sum of a contiguous subarray
    for i in range(1, n):
        max_sum = max(max_sum, original_sum + i * max_sum)
    
    # Calculate the sum of the repeated array
    repeated_sum = original_sum * k
    
    # The maximum sum of the repeated array will be the maximum of the original sum and the repeated sum
    max_sum = max(max_sum, repeated_sum)
    
    return max_sum
