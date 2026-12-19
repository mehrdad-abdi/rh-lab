def max_sub_array_sum_repeated(arr, n, k):
    max_sum = 0
    current_sum = 0
    for i in range(len(arr)):
        current_sum += arr[i]
        if current_sum > max_sum:
            max_sum = current_sum
        if current_sum < 0:
            current_sum = 0
    # Multiply the max sum by k and return
    return max_sum * k
