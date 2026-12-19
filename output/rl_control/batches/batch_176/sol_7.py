def max_sum(arr):
    n = len(arr)
    if n == 0:
        return 0
    
    # Initialize the dp arrays for increasing and decreasing subseq sums
    inc = [0] * n
    dec = [0] * n
    
    # Fill the inc array
    inc[0] = arr[0]
    for i in range(1, n):
        inc[i] = max(inc[i-1], arr[i])
    
    # Fill the dec array
    dec[n-1] = arr[n-1]
    for i in range(n-2, -1, -1):
        dec[i] = max(dec[i+1], arr[i])
    
    # Calculate the maximum sum of bitonic subsequence
    max_sum = 0
    for i in range(n):
        max_sum = max(max_sum, inc[i] + dec[i] - arr[i])
    
    return max_sum

# Test cases
assert max_sum([1, 15, 51, 45, 33, 100, 12, 18, 9]) == 194
assert max_sum([80, 60, 30, 40, 20, 10]) == 210
assert max_sum([2, 3 ,14, 16, 21, 23, 29, 30]) == 138
