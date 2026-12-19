from typing import List

def max_sum(arr: List[int]) -> int:
    n = len(arr)
    dp_up = [arr[i] for i in range(n)]
    dp_down = [arr[i] for i in range(n)]
    
    # Compute max sum increasing subsequence
    for i in range(1, n):
        for j in range(i):
            if arr[i] > arr[j] and dp_up[i] < dp_up[j] + arr[i]:
                dp_up[i] = dp_up[j] + arr[i]
    
    # Compute max sum decreasing subsequence
    for i in range(n - 2, -1, -1):
        for j in range(i + 1, n):
            if arr[i] > arr[j] and dp_down[i] < dp_down[j] + arr[i]:
                dp_down[i] = dp_down[j] + arr[i]
    
    # Find the maximum sum of a bitonic subsequence
    max_sum = 0
    for i in range(n):
        max_sum = max(max_sum, dp_up[i] + dp_down[i] - arr[i])
    
    return max_sum

# Check function with provided data points
assert max_sum([1, 15, 51, 45, 33, 100, 12, 18, 9]) == 194
assert max_sum([80, 60, 30, 40, 20, 10]) == 210
assert max_sum([2, 3 ,14, 16, 21, 23, 29, 30]) == 138
