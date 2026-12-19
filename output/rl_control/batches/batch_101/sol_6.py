def max_sum(arr):
    n = len(arr)
    dp_increase = [0] * n
    dp_decrease = [0] * n
    
    # Fill dp_increase array
    for i in range(n):
        dp_increase[i] = arr[i]
        for j in range(i):
            if arr[j] < arr[i] and dp_increase[i] < dp_increase[j] + arr[i]:
                dp_increase[i] = dp_increase[j] + arr[i]
    
    # Fill dp_decrease array
    for i in range(n - 1, -1, -1):
        dp_decrease[i] = arr[i]
        for j in range(i + 1, n):
            if arr[j] < arr[i] and dp_decrease[i] < dp_decrease[j] + arr[i]:
                dp_decrease[i] = dp_decrease[j] + arr[i]
    
    # Find the maximum sum of bitonic subsequence
    max_sum = 0
    for i in range(n):
        max_sum = max(max_sum, dp_increase[i] + dp_decrease[i] - arr[i])
    
    return max_sum

# Check function with provided data points
assert max_sum([1, 15, 51, 45, 33, 100, 12, 18, 9]) == 194
assert max_sum([80, 60, 30, 40, 20, 10]) == 210
assert max_sum([2, 3, 14, 16, 21, 23, 29, 30]) == 138
