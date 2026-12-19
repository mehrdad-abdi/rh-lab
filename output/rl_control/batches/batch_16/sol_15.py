from typing import List

def max_sum(nums: List[int]) -> int:
    n = len(nums)
    # Initialize dp arrays for increasing and decreasing subsequences
    inc = [1] * n
    dec = [1] * n
    
    # Fill in the dp arrays for increasing subsequences
    for i in range(1, n):
        for j in range(i):
            if nums[i] > nums[j]:
                inc[i] = max(inc[i], inc[j] + 1)
    
    # Fill in the dp arrays for decreasing subsequences
    for i in range(n - 2, -1, -1):
        for j in range(i + 1, n):
            if nums[i] > nums[j]:
                dec[i] = max(dec[i], dec[j] + 1)
    
    # Find the maximum sum of bitonic subsequences
    max_sum_bitonic = 0
    for i in range(n):
        max_sum_bitonic = max(max_sum_bitonic, inc[i] + dec[i] - 1)
    
    return max_sum_bitonic
