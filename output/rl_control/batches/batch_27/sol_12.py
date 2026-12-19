def max_sum(arr):
    n = len(arr)
    if n == 0:
        return 0
    left = [0] * n
    right = [0] * n
    max_sum = arr[0]
    
    for i in range(n):
        left[i] = arr[i]
        for j in range(i):
            if arr[j] < arr[i] and left[i] < left[j] + arr[i]:
                left[i] = left[j] + arr[i]
        max_sum = max(max_sum, left[i])
    
    for i in range(n - 1, -1, -1):
        right[i] = arr[i]
        for j in range(i + 1, n):
            if arr[j] < arr[i] and right[i] < right[j] + arr[i]:
                right[i] = right[j] + arr[i]
        max_sum = max(max_sum, right[i])
    
    max_sum_with_breakpoint = 0
    for i in range(n):
        max_sum_with_breakpoint = max(max_sum_with_breakpoint, left[i] + right[i] - arr[i])
    
    return max_sum_with_breakpoint
