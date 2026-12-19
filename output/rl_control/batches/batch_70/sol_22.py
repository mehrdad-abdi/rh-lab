def max_sum(nums):
    n = len(nums)
    if n == 0:
        return 0

    # Initialize the dp arrays for increasing and decreasing subsequences
    dp_inc = [nums[i] for i in range(n)]
    dp_dec = [nums[i] for i in range(n)]

    # Calculate the maximum sum of increasing subsequences
    for i in range(1, n):
        for j in range(i):
            if nums[i] > nums[j] and dp_inc[i] < dp_inc[j] + nums[i]:
                dp_inc[i] = dp_inc[j] + nums[i]

    # Calculate the maximum sum of decreasing subsequences
    for i in range(n - 2, -1, -1):
        for j in range(i + 1, n):
            if nums[i] > nums[j] and dp_dec[i] < dp_dec[j] + nums[i]:
                dp_dec[i] = dp_dec[j] + nums[i]

    # Find the maximum sum of a bitonic subsequence
    max_sum_bitonic = 0
    for i in range(n):
        max_sum_bitonic = max(max_sum_bitonic, dp_inc[i] + dp_dec[i] - nums[i])

    return max_sum_bitonic
