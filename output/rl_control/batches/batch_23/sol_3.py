def max_sub_array_sum_repeated(arr, n, k):
    # Calculate the sum of the original array
    total_sum = sum(arr)
    
    # Calculate the sum of the array after being repeated k times
    repeated_sum = total_sum * k
    
    # Calculate the sum of the maximum subarray in the original array
    max_subarray_sum = max(arr)
    
    # If the maximum subarray sum is greater than 0, we can find the maximum subarray sum in the repeated array
    if max_subarray_sum > 0:
        max_repeated_subarray_sum = max([max_subarray_sum * k for _ in range(k)])
    else:
        max_repeated_subarray_sum = repeated_sum
    
    # Return the maximum subarray sum in the repeated array
    return max_repeated_subarray_sum
