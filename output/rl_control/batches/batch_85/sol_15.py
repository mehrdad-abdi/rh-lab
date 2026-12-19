def max_sub_array_sum_repeated(arr, n, k):
    max_sum = float('-inf')
    total_sum = 0
    for _ in range(k):
        total_sum += sum(arr)
        if total_sum > max_sum:
            max_sum = total_sum
    return max_sum
