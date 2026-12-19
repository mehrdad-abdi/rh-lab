def max_sub_array_sum_repeated(arr, k, n):
    # Find the maximum sum of a contiguous subarray in the original array
    max_sum = max(arr)
    
    # If the maximum sum is less than 0, it means all elements in the array are negative
    # In such case, the maximum sum of the repeated array will be the sum of the maximum element
    # repeated k times
    if max_sum < 0:
        return max_sum * k
    
    # Calculate the prefix and suffix sums of the modified array
    prefix_sum = [0] * n
    suffix_sum = [0] * n
    
    # Calculate the prefix sums
    prefix_sum[0] = arr[0]
    for i in range(1, n):
        prefix_sum[i] = prefix_sum[i-1] + arr[i]
    
    # Calculate the suffix sums
    suffix_sum[n-1] = arr[n-1]
    for i in range(n-2, -1, -1):
        suffix_sum[i] = suffix_sum[i+1] + arr[i]
    
    max_sum_repeated = 0
    # Calculate the maximum sum of the repeated array
    for i in range(n):
        max_sum_repeated = max(max_sum_repeated, prefix_sum[i] + suffix_sum[n-1-i] - arr[i])
    
    return max_sum_repeated
