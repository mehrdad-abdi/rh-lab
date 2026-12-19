def max_sub_array_sum_repeated(nums, k, n):
    max_sum = float('-inf')
    current_sum = 0

    # Calculate the sum of the first n elements of the original array
    for num in nums[:n]:
        current_sum += num

    # Update the maximum sum found so far
    max_sum = max(max_sum, current_sum)

    # Calculate the sum of each consecutive set of n elements in the repeated array
    for i in range(n, len(nums)):
        current_sum = current_sum + nums[i] - nums[i - n]

        # Update the maximum sum found so far
        max_sum = max(max_sum, current_sum)

    return max_sum * k
