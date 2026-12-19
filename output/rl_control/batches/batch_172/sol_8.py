def max_sub_array_sum_repeated(arr, n, k):
    def max_sub_array_sum(arr):
        max_current = arr[0]
        max_global = arr[0]
        for num in arr[1:]:
            max_current = max(num, max_current + num)
            max_global = max(max_global, max_current)
        return max_global
    
    repeated_arr = arr * k
    return max_sub_array_sum(repeated_arr)

# Test cases
assert max_sub_array_sum_repeated([10, 20, -30, -1], 4, 3) == 30
assert max_sub_array_sum_repeated([-1, 10, 20], 3, 2) == 59
assert max_sub_array_sum_repeated([-1, -2, -3], 3, 3) == -1
