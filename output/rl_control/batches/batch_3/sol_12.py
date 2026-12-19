def max_sub_array_sum_repeated(arr, k, n):
    # Initialize the current maximum subarray sum
    current_max = max_subarray_sum = arr[0]
    # Iterate through the array to find the maximum subarray sum
    for i in range(1, n):
        current_max = max(arr[i], current_max + arr[i])
        max_subarray_sum = max(max_subarray_sum, current_max)
    # Return the maximum subarray sum repeated k times
    return max_subarray_sum * k
