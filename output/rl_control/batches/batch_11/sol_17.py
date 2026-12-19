def max_sub_array_sum_repeated(arr, n, k):
    # Find the maximum sum of the array in the original form
    max_sum = float('-inf')
    for i in range(len(arr)):
        current_sum = arr[i]
        for j in range(1, k):
            current_sum += arr[(i + j) % len(arr)]
        max_sum = max(max_sum, current_sum)
    return max_sum
