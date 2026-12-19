def max_sub_array_sum_repeated(arr, k, times):
    # Find the maximum sum of a contiguous subarray in the original array
    max_sum = float('-inf')
    current_sum = 0
    for num in arr:
        current_sum += num
        max_sum = max(max_sum, current_sum)
        if current_sum < 0:
            current_sum = 0

    # Calculate the total sum if the array is repeated k times
    total_sum = max_sum * times

    # Find the maximum sum of a contiguous subarray in the repeated array
    max_sum_repeated = float('-inf')
    current_sum = 0
    for num in repeated_array:
        current_sum += num
        max_sum_repeated = max(max_sum_repeated, current_sum)
        if current_sum < 0:
            current_sum = 0

    return max(max_sum_repeated, total_sum)
