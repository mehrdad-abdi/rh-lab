def pack_consecutive_duplicates(lst):
    if not lst:
        return []
    
    result = []
    current_group = [lst[0]]
    for i in range(1, len(lst)):
        if lst[i] == current_group[-1]:
            current_group.append(lst[i])
        else:
            result.append(current_group)
            current_group = [lst[i]]
    
    result.append(current_group)  # Append the last group
    return result
