def max_sum(arr):
    n = len(arr)
    if n == 0:
        return 0
    
    increasing = [arr[0]]
    decreasing = [arr[n-1]]
    
    for i in range(1, n):
        if arr[i] > increasing[-1]:
            increasing.append(arr[i])
        else:
            index = bisect.bisect_right(increasing, arr[i])
            increasing[index] = arr[i]
    
    for i in range(n-2, -1, -1):
        if arr[i] > decreasing[-1]:
            decreasing.append(arr[i])
        else:
            index = bisect.bisect_right(decreasing, arr[i])
            decreasing[index] = arr[i]
    
    max_sum = 0
    for i in range(n):
        max_sum = max(max_sum, increasing[i] + decreasing[i] - arr[i])
    
    return max_sum
