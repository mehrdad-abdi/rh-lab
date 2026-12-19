def max_sum(arr):
    n = len(arr)
    increasing = [[arr[i]] for i in range(n)]
    decreasing = [[arr[i]] for i in range(n)]
    
    for i in range(1, n):
        for j in range(i):
            if arr[j] < arr[i]:
                increasing[i].append(arr[i] + increasing[j][0])
    for i in range(n-2, -1, -1):
        for j in range(i+1, n):
            if arr[j] < arr[i]:
                decreasing[i].append(arr[i] + decreasing[j][0])
    
    max_sum = 0
    for i in range(n):
        max_sum = max(max_sum, max(increasing[i]) + max(decreasing[i]))
    
    return max_sum

# Check function with provided data points
assert max_sum([1, 15, 51, 45, 33, 100, 12, 18, 9]) == 194
assert max_sum([80, 60, 30, 40, 20, 10]) == 210
assert max_sum([2, 3 ,14, 16, 21, 23, 29, 30]) == 138
