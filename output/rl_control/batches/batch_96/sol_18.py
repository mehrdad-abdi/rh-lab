def max_sub_array_sum_repeated(arr, n, k):
    max_sum = float('-inf')
    for i in range(k):
        current_sum = 0
        for num in arr:
            current_sum += num
            max_sum = max(max_sum, current_sum)
    return max_sum

# Check function
assert max_sub_array_sum_repeated([10, 20, -30, -1], 4, 3) == 30
assert max_sub_array_sum_repeated([-1, 10, 20], 3, 2) == 59
assert max_sub_array_sum_repeated([-1, -2, -3], 3, 3) == -1
