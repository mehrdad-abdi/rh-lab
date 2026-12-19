def max_sum(arr):
    n = len(arr)
    # Initialize arrays to store maximum sum of increasing and decreasing subsequences
    increasing = [arr[i] for i in range(n)]
    decreasing = [arr[i] for i in range(n)]
    
    # Calculate maximum sum of increasing subsequences
    for i in range(1, n):
        for j in range(i):
            if arr[i] > arr[j] and increasing[i] < increasing[j] + arr[i]:
                increasing[i] = increasing[j] + arr[i]
    
    # Calculate maximum sum of decreasing subsequences
    for i in range(n - 2, -1, -1):
        for j in range(i + 1, n):
            if arr[i] > arr[j] and decreasing[i] < decreasing[j] + arr[i]:
                decreasing[i] = decreasing[j] + arr[i]
    
    # The maximum sum of a bitonic subsequence is the maximum value in the increasing array
    # plus the maximum value in the decreasing array minus the value at the intersection point
    max_sum_bitonic = 0
    for i in range(n):
        max_sum_bitonic = max(max_sum_bitonic, increasing[i] + decreasing[i] - arr[i])
    
    return max_sum_bitonic

# Check function with provided data points
def check_function():
    assert max_sum([1, 15, 51, 45, 33, 100, 12, 18, 9]) == 194
    assert max_sum([80, 60, 30, 40, 20, 10]) == 210
    assert max_sum([2, 3 ,14, 16, 21, 23, 29, 30]) == 138
    print("All test cases passed.")

check_function()
