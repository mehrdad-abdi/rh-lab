def max_sum(arr):
    n = len(arr)
    increasing = [arr[0]]
    decreasing = [arr[-1]]
    
    for i in range(1, n):
        increasing.append(max(increasing[-1], arr[i]))
    for i in range(n-2, -1, -1):
        decreasing.append(max(decreasing[-1], arr[i]))
    
    max_sum = 0
    for i in range(n):
        max_sum = max(max_sum, increasing[i] + decreasing[i] - arr[i])
    return max_sum
