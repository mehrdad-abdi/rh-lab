def max_sum(arr):
    n = len(arr)
    left_max = [0] * n
    right_max = [0] * n
    
    # Fill left_max
    left_max[0] = arr[0]
    for i in range(1, n):
        left_max[i] = max(left_max[i - 1], arr[i])
    
    # Fill right_max
    right_max[n - 1] = arr[n - 1]
    for i in range(n - 2, -1, -1):
        right_max[i] = max(right_max[i + 1], arr[i])
    
    max_sum = 0
    for i in range(n):
        max_sum = max(max_sum, left_max[i] + right_max[i] - arr[i])
    
    return max_sum

# Check function
assert max_sum([1, 15, 51, 45, 33, 100, 12, 18, 9]) == 194
assert max_sum([80, 60, 30, 40, 20, 10]) == 210
assert max_sum([2, 3 ,14, 16, 21, 23, 29, 30]) == 138
