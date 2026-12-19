def max_sub_array_sum_repeated(arr, n, k):
    def max_sub_array_sum_sub(arr):
        max_sum = current_sum = arr[0]
        for num in arr[1:]:
            current_sum = max(num, current_sum + num)
            max_sum = max(max_sum, current_sum)
        return max_sum
    
    total_sum = sum(arr) * k
    max_sum_sub = max_sub_array_sum_sub(arr)
    if max_sum_sub > total_sum - max_sum_sub:
        return max_sum_sub
    else:
        return total_sum

# Test cases
assert max_sub_array_sum_repeated([10, 20, -30, -1], 4, 3) == 30
assert max_sub_array_sum_repeated([-1, 10, 20], 3, 2) == 59
assert max_sub_array_sum_repeated([-1, -2, -3], 3, 3) == -1
