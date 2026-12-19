def max_sum(nums):
    n = len(nums)
    dp_up = [nums[i] for i in range(n)]
    dp_down = [nums[i] for i in range(n)]

    # Calculate maximum sum of increasing subsequence
    for i in range(1, n):
        for j in range(i):
            if nums[i] > nums[j] and dp_up[i] < dp_up[j] + nums[i]:
                dp_up[i] = dp_up[j] + nums[i]

    # Calculate maximum sum of decreasing subsequence
    for i in range(n - 2, -1, -1):
        for j in range(i + 1, n):
            if nums[i] > nums[j] and dp_down[i] < dp_down[j] + nums[i]:
                dp_down[i] = dp_down[j] + nums[i]

    # Find the maximum sum of a bitonic subsequence
    max_sum = 0
    for i in range(n):
        max_sum = max(max_sum, dp_up[i] + dp_down[i] - nums[i])

    return max_sum

# Test cases
assert max_sum([1, 15, 51, 45, 33, 100, 12, 18, 9]) == 194
assert max_sum([80, 60, 30, 40, 20, 10]) == 210
assert max_sum([2, 3, 14, 16, 21, 23, 29, 30]) == 138
