def max_sub_array_sum_repeated(arr, n, k):
    max_sum = float('-inf')
    current_sum = 0
    
    for i in range(n):
        current_sum += arr[i]
        max_sum = max(max_sum, current_sum)
        if current_sum < 0:
            current_sum = 0
    
    # Repeat the process k-1 times
    for _ in range(k - 1):
        for i in range(n):
            current_sum += arr[i]
            max_sum = max(max_sum, current_sum)
            if current_sum < 0:
                current_sum = 0
    
    return max_sum
