def max_sub_array_sum_repeated(arr, n, k):
    if not arr:
        return 0
    
    # Find the maximum sum of a contiguous subarray in the original array
    max_sub_array_sum = float('-inf')
    current_sum = 0
    for num in arr:
        current_sum += num
        max_sub_array_sum = max(max_sub_array_sum, current_sum)
        if current_sum < 0:
            current_sum = 0
    
    # Find the maximum sum of a contiguous subarray in the repeated array
    total_sum = sum(arr) * k
    max_sum_repeated = float('-inf')
    max_current_sum = 0
    for i in range(0, total_sum + 1):
        if i < n:
            max_current_sum += arr[i % n]
        else:
            max_current_sum += arr[(i - n) % n]
        max_sum_repeated = max(max_sum_repeated, max_current_sum)
    
    return max(max_sub_array_sum, max_sum_repeated)
