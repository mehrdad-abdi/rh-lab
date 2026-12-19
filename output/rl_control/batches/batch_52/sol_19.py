def max_sub_array_sum_repeated(arr, n, k):
    def max_sub_array_sum(nums):
        max_current = max_global = nums[0]
        for num in nums[1:]:
            max_current = max(num, max_current + num)
            max_global = max(max_global, max_current)
        return max_global
    
    total_sum = sum(arr) * k
    max_sub_array_sum_of_parts = max_sub_array_sum(arr)
    
    if max_sub_array_sum_of_parts > 0:
        return max_sub_array_sum_of_parts
    else:
        return total_sum
