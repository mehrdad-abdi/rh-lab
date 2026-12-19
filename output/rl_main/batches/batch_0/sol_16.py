def max_sum(arr):
    n = len(arr)
    if n == 0:
        return 0
    up = [0] * n
    down = [0] * n
    max_sum = 0
    
    for i in range(n):
        up[i] = arr[i]
        for j in range(i):
            if arr[i] > arr[j]:
                up[i] = max(up[i], up[j] + arr[i])
        down[i] = arr[i]
        for j in range(i):
            if arr[i] > arr[j]:
                down[i] = max(down[i], down[j] + arr[i])
        max_sum = max(max_sum, up[i] + down[i] - arr[i])
    
    return max_sum
