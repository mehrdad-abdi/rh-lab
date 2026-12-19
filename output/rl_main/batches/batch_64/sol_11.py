def max_sub_array_sum_repeated(arr, n, k):
    max_sum = current_sum = 0
    for i in range(len(arr)):
        current_sum += arr[i]
        if current_sum > max_sum:
            max_sum = current_sum
        if current_sum < 0:
            current_sum = 0
    total_sum = max_sum * n
    for i in range(len(arr)):
        total_sum += arr[i]
    return max(total_sum, max_sum * n)
