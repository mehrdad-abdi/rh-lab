def max_sum(arr):
    n = len(arr)
    max_sum_arr = [0] * n
    min_sum_arr = [0] * n
    max_sum_arr[0] = arr[0]
    min_sum_arr[0] = arr[0]
    for i in range(1, n):
        max_sum_arr[i] = max(arr[i], max_sum_arr[i-1] + arr[i])
        min_sum_arr[i] = min(arr[i], min_sum_arr[i-1] + arr[i])
    max_result = 0
    for i in range(n):
        max_result = max(max_result, max_sum_arr[i] - min_sum_arr[i])
    return max_result
