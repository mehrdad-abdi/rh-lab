def max_sum(arr):
    n = len(arr)
    increasing = [0] * n
    decreasing = [0] * n
    
    for i in range(n):
        increasing[i] = arr[i]
        for j in range(i):
            if arr[i] > arr[j]:
                increasing[i] = max(increasing[i], increasing[j] + arr[i])
        
        decreasing[i] = arr[i]
        for j in range(i):
            if arr[i] > arr[j]:
                decreasing[i] = max(decreasing[i], decreasing[j] + arr[i])
    
    max_sum = 0
    for i in range(n):
        max_sum = max(max_sum, increasing[i] + decreasing[i] - arr[i])
    
    return max_sum
