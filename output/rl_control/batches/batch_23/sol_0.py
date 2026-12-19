def max_sub_array_sum_repeated(arr, n, k):
    # Function to find the maximum subarray sum using Kadane's algorithm
    def max_sub_array_sum(arr):
        max_so_far = max_current = arr[0]
        for num in arr[1:]:
            max_current = max(num, max_current + num)
            max_so_far = max(max_so_far, max_current)
        return max_so_far
    
    # Calculate the sum of repeated array
    repeated_sum = sum(arr) * k
    
    # If the repeated sum is negative, return 0 (no subarray sum exists)
    if repeated_sum < 0:
        return 0
    
    # Find the maximum subarray sum in the repeated array
    max_subarray_sum_in_repeated = max_sub_array_sum(repeated_sum)
    
    return max_subarray_sum_in_repeated
