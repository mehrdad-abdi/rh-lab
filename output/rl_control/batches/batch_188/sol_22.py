def max_sum(arr):
    n = len(arr)
    # Initialize dp arrays
    increasing = [0] * n
    decreasing = [0] * n
    
    # Compute maximum increasing subsequence
    for i in range(n):
        increasing[i] = arr[i]
        for j in range(i):
            if arr[j] < arr[i] and increasing[i] < increasing[j] + arr[i]:
                increasing[i] = increasing[j] + arr[i]
    
    # Compute maximum decreasing subsequence
    for i in range(n - 1, -1, -1):
        decreasing[i] = arr[i]
        for j in range(i + 1, n):
            if arr[j] < arr[i] and decreasing[i] < decreasing[j] + arr[i]:
                decreasing[i] = decreasing[j] + arr[i]
    
    # Find the maximum sum of bitonic subsequence
    max_sum = 0
    for i in range(n):
        max_sum = max(max_sum, increasing[i] + decreasing[i] - arr[i])
    
    return max_sum

# Check function with provided data points
assert max_sum([1, 15, 51, 45, 33, 100, 12, 18, 9]) == 194
assert max_sum([80, 60, 30, 40, 20, 10]) == 210
assert max_sum([2, 3, 14, 16, 21, 23, 29, 30]) == 138
