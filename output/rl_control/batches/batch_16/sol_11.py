def max_sum(arr):
    n = len(arr)
    up = [0] * n
    down = [0] * n
    
    # Fill up array
    for i in range(n):
        for j in range(i):
            if arr[i] > arr[j] and up[i] < up[j] + arr[i]:
                up[i] = up[j] + arr[i]
    
    # Fill down array
    for i in range(n - 1, -1, -1):
        for j in range(i + 1, n):
            if arr[i] > arr[j] and down[i] < down[j] + arr[i]:
                down[i] = down[j] + arr[i]
    
    # Find the maximum sum
    max_sum = 0
    for i in range(n):
        max_sum = max(max_sum, up[i] + down[i] - arr[i])
    
    return max_sum
