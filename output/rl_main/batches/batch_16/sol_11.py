import numpy as np

def max_sum(nums):
    dp = np.zeros((len(nums), len(nums)))
    for i in range(len(nums)):
        for j in range(i):
            if nums[i] > nums[j] and (i == 0 or dp[j][i] < dp[i - 1][i]):
                dp[i][j] = dp[j][i] + nums[i]
    return np.max(dp)

# Test cases
assert max_sum([1, 15, 51, 45, 33, 100, 12, 18, 9]) == 194
assert max_sum([80, 60, 30, 40, 20, 10]) == 210
assert max_sum([2, 3 ,14, 16, 21, 23, 29, 30]) == 138
