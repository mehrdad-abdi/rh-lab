def max_sub_array_sum_repeated(arr, k, n):
    def max_sub_array_sum(arr):
        max_so_far = arr[0]
        max_current = arr[0]
        for num in arr[1:]:
            max_current = max(num, max_current + num)
            max_so_far = max(max_so_far, max_current)
        return max_so_far

    return max_sub_array_sum(arr * k) % 1000000007
