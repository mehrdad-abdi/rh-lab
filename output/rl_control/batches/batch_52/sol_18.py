def max_sub_array_sum_repeated(arr, k, n):
    # Calculate the length of the original array
    len_arr = len(arr)
    
    # Calculate the length of the repeated array
    len_repeated_arr = len_arr * k
    
    # Calculate the prefix sums of the repeated array
    prefix_sums = [0] * len_repeated_arr
    prefix_sums[0] = arr[0]
    for i in range(1, len_repeated_arr):
        prefix_sums[i] = prefix_sums[i - 1] + arr[i % len_arr]
    
    # Find the maximum subarray sum in the repeated array
    max_sum = float('-inf')
    for i in range(len_repeated_arr):
        max_sum = max(max_sum, prefix_sums[i])
    
    return max_sum
