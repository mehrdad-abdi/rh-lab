def max_sub_array_sum_repeated(arr, k, n):
    max_sum = arr[0]
    current_sum = arr[0]
    
    for i in range(1, n):
        current_sum = max(arr[i], current_sum + arr[i])
        max_sum = max(max_sum, current_sum)
    
    # The largest sum of a contiguous array in the modified array
    # is obtained by summing the max sum of each repeating subarray
    return max_sum * k
