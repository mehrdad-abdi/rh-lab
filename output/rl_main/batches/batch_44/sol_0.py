def max_sub_array_sum_repeated(arr, k, n):
    max_sum = float('-inf')
    for _ in range(k):
        current_sum = 0
        for num in arr * n:
            current_sum += num
            max_sum = max(max_sum, current_sum)
    return max_sum
