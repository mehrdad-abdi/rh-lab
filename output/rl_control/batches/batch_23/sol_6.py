def max_sub_array_sum_repeated(arr, n, k):
    # Calculate the prefix sum array
    prefix_sum = [0] * (n * k + 1)
    for i in range(1, n * k + 1):
        prefix_sum[i] = prefix_sum[i - 1] + arr[(i - 1) % n]
    
    # Calculate the maximum sum of subarrays using Kadane's algorithm
    max_sum = 0
    current_sum = 0
    for i in range(1, n * k + 1):
        current_sum = max(prefix_sum[i], current_sum + prefix_sum[i])
        max_sum = max(max_sum, current_sum)
    
    return max_sum
