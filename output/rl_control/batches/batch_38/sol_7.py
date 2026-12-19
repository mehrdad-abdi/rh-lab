def pack_consecutive_duplicates(nums):
    if not nums:
        return []
    
    result = []
    current_group = [nums[0]]
    
    for num in nums[1:]:
        if num == current_group[-1]:
            current_group.append(num)
        else:
            result.append(current_group)
            current_group = [num]
    
    result.append(current_group)
    return result
