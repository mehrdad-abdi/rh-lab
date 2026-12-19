def max_sum(arr):
    n = len(arr)
    if n == 0:
        return 0
    
    # Initialize dp arrays for increasing and decreasing subsequences
    dp_inc = [arr[i] for i in range(n)]
    dp_dec = [arr[i] for i in range(n)]
    
    # Calculate the maximum sum of increasing subsequences
    for i in range(1, n):
        for j in range(i):
            if arr[j] < arr[i]:
                dp_inc[i] = max(dp_inc[i], dp_inc[j] + arr[i])
    
    # Calculate the maximum sum of decreasing subsequences
    for i in range(n-2, -1, -1):
        for j in range(i+1, n):
            if arr[j] < arr[i]:
                dp_dec[i] = max(dp_dec[i], dp_dec[j] + arr[i])
    
    # Find the maximum sum of bitonic subsequences
    max_sum_bitonic = 0
    for i in range(n):
        max_sum_bitonic = max(max_sum_bitonic, dp_inc[i] + dp_dec[i] - arr[i])
    
    return max_sum_bitonic

# Check function to verify the correctness of the solution
def check():
    assert max_sum([1, 15, 51, 45, 33, 100, 12, 18, 9]) == 194
    assert max_sum([80, 60, 30, 40, 20, 10]) == 210
    assert max_sum([2, 3 ,14, 16, 21, 23, 29, 30]) == 138
    print("All tests passed!")

check()
