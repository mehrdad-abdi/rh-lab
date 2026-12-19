def max_sub_array_sum_repeated(arr, k, n):
    total_sum = sum(arr)
    max_sum = arr[0]
    for i in range(1, len(arr)):
        max_sum = max(max_sum, max_sum + arr[i])
    max_sum = max(max_sum, total_sum * k)
    return max_sum
