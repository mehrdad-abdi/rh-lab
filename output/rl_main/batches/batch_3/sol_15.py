def max_sub_array_sum_repeated(arr, k, n):
    # Find the maximum subarray sum in the original array
    max_sum = float('-inf')
    current_sum = 0
    for num in arr:
        current_sum += num
        max_sum = max(max_sum, current_sum)
        if current_sum < 0:
            current_sum = 0

    # Return the maximum subarray sum in the modified array
    return max_sum * k
