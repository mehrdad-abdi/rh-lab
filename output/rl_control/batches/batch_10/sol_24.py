def pack_consecutive_duplicates(lst):
    result = []
    current_group = [lst[0]]
    
    for item in lst[1:]:
        if item == current_group[-1]:
            current_group.append(item)
        else:
            result.append(current_group)
            current_group = [item]
    
    if current_group:  # Add the last group if not empty
        result.append(current_group)
    
    return result
