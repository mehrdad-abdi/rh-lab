def max_sub_array_sum_repeated(arr, n, k):
    max_sum, current_sum = float('-inf'), 0
    for i in range(2 * n):
        current_sum += arr[i % n]
        max_sum = max(max_sum, current_sum)
        if current_sum < 0:
            current_sum = 0
    return max_sum
