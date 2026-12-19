def max_sub_array_sum_repeated(arr, n, k):
    max_sum = float('-inf')
    current_sum = 0
    for i in range(k * len(arr)):
        current_sum += arr[i % len(arr)]
        max_sum = max(max_sum, current_sum)
    return max_sum
