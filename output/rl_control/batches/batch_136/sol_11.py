from typing import List

def max_sum(arr: List[int]) -> int:
    n = len(arr)
    max_sum_increasing = [arr[i] for i in range(n)]
    max_sum_decreasing = [arr[i] for i in range(n)]
    
    # Calculate the maximum sum of increasing subsequence
    for i in range(1, n):
        for j in range(i):
            if arr[i] > arr[j] and max_sum_increasing[i] < max_sum_increasing[j] + arr[i]:
                max_sum_increasing[i] = max_sum_increasing[j] + arr[i]
    
    # Calculate the maximum sum of decreasing subsequence
    for i in range(n - 2, -1, -1):
        for j in range(i + 1, n):
            if arr[i] > arr[j] and max_sum_decreasing[i] < max_sum_decreasing[j] + arr[i]:
                max_sum_decreasing[i] = max_sum_decreasing[j] + arr[i]
    
    # Find the maximum sum of a bitonic subsequence
    max_sum_bitonic = 0
    for i in range(n):
        max_sum_bitonic = max(max_sum_bitonic, max_sum_increasing[i] + max_sum_decreasing[i] - arr[i])
    
    return max_sum_bitonic

# Test cases
assert max_sum([1, 15, 51, 45, 33, 100, 12, 18, 9]) == 194
assert max_sum([80, 60, 30, 40, 20, 10]) == 210
assert max_sum([2, 3 ,14, 16, 21, 23, 29, 30]) == 138
