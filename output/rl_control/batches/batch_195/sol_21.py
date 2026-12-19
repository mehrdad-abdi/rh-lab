def max_sum(arr):
    n = len(arr)
    up = [arr[i] for i in range(n)]
    down = [arr[i] for i in range(n)]
    
    # Compute max sum of increasing subsequences
    for i in range(1, n):
        for j in range(i):
            if arr[i] > arr[j] and up[i] < up[j] + arr[i]:
                up[i] = up[j] + arr[i]
    
    # Compute max sum of decreasing subsequences
    for i in range(n - 2, -1, -1):
        for j in range(i + 1, n):
            if arr[i] > arr[j] and down[i] < down[j] + arr[i]:
                down[i] = down[j] + arr[i]
    
    # Find the maximum sum of bitonic subsequences
    max_sum = 0
    for i in range(n):
        max_sum = max(max_sum, up[i] + down[i] - arr[i])
    
    return max_sum

# Test cases
assert max_sum([1, 15, 51, 45, 33, 100, 12, 18, 9]) == 194
assert max_sum([80, 60, 30, 40, 20, 10]) == 210
assert max_sum([2, 3, 14, 16, 21, 23, 29, 30]) == 138
