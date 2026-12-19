def max_sub_array_sum_repeated(arr, n, k):
    max_sum = 0
    current_sum = 0
    for i in range(n):
        current_sum += arr[i]
        max_sum = max(max_sum, current_sum)
        if current_sum < 0:
            current_sum = 0
    repeated_sum = max_sum * k
    current_sum = 0
    for i in range(n):
        current_sum += arr[i]
        repeated_sum += current_sum
        if current_sum < 0:
            current_sum = 0
    max_sum = max(max_sum, current_sum)
    return max_sum
