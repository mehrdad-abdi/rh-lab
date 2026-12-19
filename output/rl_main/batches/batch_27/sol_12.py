def max_sum(arr):
    n = len(arr)
    increasing = [arr[0]]
    decreasing = [arr[n-1]]
    max_increasing = [arr[0]]
    max_decreasing = [arr[n-1]]
    
    for i in range(1, n):
        if arr[i] > increasing[-1]:
            increasing.append(arr[i])
            max_increasing.append(max(max_increasing[-1], arr[i]))
        else:
            increasing.append(increasing[-1])
            max_increasing.append(max_increasing[-1])
    
    for i in range(n-2, -1, -1):
        if arr[i] > decreasing[-1]:
            decreasing.append(arr[i])
            max_decreasing.append(max(max_decreasing[-1], arr[i]))
        else:
            decreasing.append(decreasing[-1])
            max_decreasing.append(max_decreasing[-1])
    
    max_sum = 0
    for i in range(n):
        max_sum = max(max_sum, max_increasing[i] + max_decreasing[i] - arr[i])
    
    return max_sum
