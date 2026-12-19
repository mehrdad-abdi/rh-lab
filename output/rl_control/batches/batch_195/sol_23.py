def max_sum(arr):
    n = len(arr)
    max_increasing = [arr[i] for i in range(n)]
    max_decreasing = [arr[i] for i in range(n)]
    
    for i in range(1, n):
        for j in range(i):
            if arr[j] < arr[i] and max_increasing[i] < max_increasing[j] + arr[i]:
                max_increasing[i] = max_increasing[j] + arr[i]
    
    for i in range(n - 2, -1, -1):
        for j in range(i + 1, n):
            if arr[j] > arr[i] and max_decreasing[i] < max_decreasing[j] + arr[i]:
                max_decreasing[i] = max_decreasing[j] + arr[i]
    
    max_sum_bitonic = 0
    for i in range(n):
        max_sum_bitonic = max(max_sum_bitonic, max_increasing[i] + max_decreasing[i] - arr[i])
    
    return max_sum_bitonic

# Test cases
assert max_sum([1, 15, 51, 45, 33, 100, 12, 18, 9]) == 194
assert max_sum([80, 60, 30, 40, 20, 10]) == 210
assert max_sum([2, 3 ,14, 16, 21, 23, 29, 30]) == 138
