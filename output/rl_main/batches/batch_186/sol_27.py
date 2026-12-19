def pack_consecutive_duplicates(arr):
    result = []
    current_group = [arr[0]]
    
    for item in arr[1:]:
        if item == current_group[-1]:
            current_group.append(item)
        else:
            result.append(current_group)
            current_group = [item]
    
    result.append(current_group)
    return result
