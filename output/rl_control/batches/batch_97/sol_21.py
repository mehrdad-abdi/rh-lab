def max_sum(arr):
    n = len(arr)
    dp_inc = [0] * n
    dp_dec = [0] * n
    
    for i in range(n):
        dp_inc[i] = arr[i]
        dp_dec[i] = arr[i]
    
    for i in range(1, n):
        for j in range(i):
            if arr[i] > arr[j] and dp_inc[i] < dp_inc[j] + arr[i]:
                dp_inc[i] = dp_inc[j] + arr[i]
    
    for i in range(n - 2, -1, -1):
        for j in range(i + 1, n):
            if arr[i] > arr[j] and dp_dec[i] < dp_dec[j] + arr[i]:
                dp_dec[i] = dp_dec[j] + arr[i]
    
    max_sum = 0
    for i in range(n):
        max_sum = max(max_sum, dp_inc[i] + dp_dec[i] - arr[i])
    
    return max_sum

# Check function with provided data points
assert max_sum([1, 15, 51, 45, 33, 100, 12, 18, 9]) == 194
assert max_sum([80, 60, 30, 40, 20, 10]) == 210
assert max_sum([2, 3, 14, 16, 21, 23, 29, 30]) == 138
