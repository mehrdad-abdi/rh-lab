def max_sub_array_sum_repeated(arr, k, n):
    # Find the maximum subarray sum in the original array
    max_sum = float('-inf')
    for i in range(n):
        current_sum = arr[i]
        for j in range(1, k):
            current_sum += arr[(i + j) % n]
        max_sum = max(max_sum, current_sum)
    return max_sum
