def max_sub_array_sum_repeated(arr, k, repeat):
    # Calculate the sum of the original array
    original_sum = sum(arr)
    # If the sum is negative, no subarray can have a positive sum
    if original_sum < 0:
        return original_sum
    
    # Calculate the sum of the array after repetition
    repeated_sum = original_sum * repeat
    # Use Kadane's algorithm to find the maximum subarray sum in the repeated array
    max_subarray_sum = max_kadane(repeated_sum)
    
    return max_subarray_sum
