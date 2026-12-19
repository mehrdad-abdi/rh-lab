def max_sum(arr):
    n = len(arr)
    max_sum = [0] * n
    max_sum[0] = arr[0]
    
    for i in range(1, n):
        for j in range(i):
            if arr[j] < arr[i] and max_sum[j] + arr[i] > max_sum[i]:
                max_sum[i] = max_sum[j] + arr[i]
    
    max_val = 0
    for i in range(n):
        if max_sum[i] > max_val:
            max_val = max_sum[i]
    
    return max_val
