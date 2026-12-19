def max_sub_array_sum_repeated(nums, k, n):
    def max_sub_array(nums):
        max_current = max_global = nums[0]
        for num in nums[1:]:
            max_current = max(num, max_current + num)
            max_global = max(max_global, max_current)
        return max_global
    
    repeated_nums = nums * k
    return max_sub_array(repeated_nums)
