def max_sum(arr):
    n = len(arr)
    up = [0] * n
    down = [0] * n
    max_sum = 0
    
    # Fill up array
    for i in range(n):
        max_sum = max(max_sum, arr[i])
        for j in range(i):
            if arr[j] < arr[i] and up[j] + arr[i] > up[i]:
                up[i] = up[j] + arr[i]
    
    # Fill down array
    for i in range(n-1, -1, -1):
        max_sum = max(max_sum, arr[i])
        for j in range(i+1, n):
            if arr[j] < arr[i] and down[j] + arr[i] > down[i]:
                down[i] = down[j] + arr[i]
    
    # Calculate bitonic sum
    for i in range(n):
        max_sum = max(max_sum, up[i] + down[i] - arr[i])
    
    return max_sum
