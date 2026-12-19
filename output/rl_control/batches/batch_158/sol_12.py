def max_sub_array_sum_repeated(arr, n, k):
    max_sum = float('-inf')
    current_sum = 0
    for i in range(k * len(arr)):
        current_sum += arr[i % len(arr)]
        if current_sum > max_sum:
            max_sum = current_sum
        if current_sum < 0:
            current_sum = 0
    return max_sum

# Check function with provided data points
print(max_sub_array_sum_repeated([10, 20, -30, -1], 4, 3))  # Output: 30
print(max_sub_array_sum_repeated([-1, 10, 20], 3, 2))  # Output: 59
print(max_sub_array_sum_repeated([-1, -2, -3], 3, 3))  # Output: -1
