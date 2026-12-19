def pack_consecutive_duplicates(nums):
    result = []
    current_sublist = []
    for num in nums:
        if current_sublist and num == current_sublist[-1]:
            current_sublist.append(num)
        else:
            if current_sublist:
                result.append(current_sublist)
            current_sublist = [num]
    if current_sublist:
        result.append(current_sublist)
    return result
