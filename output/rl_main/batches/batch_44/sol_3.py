def max_sub_array_sum_repeated(arr, k, n):
    total_sum = sum(arr) * k
    max_sum = total_sum
    for i in range(n):
        current_sum = 0
        for j in range(k):
            current_sum += arr[i]
        max_sum = max(max_sum, current_sum)
    return max_sum
