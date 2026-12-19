def pack_consecutive_duplicates(lst):
    result = []
    current_group = []
    for item in lst:
        if not current_group or item != current_group[-1]:
            if current_group:
                result.append(current_group)
            current_group = [item]
        else:
            current_group.append(item)
    if current_group:
        result.append(current_group)
    return result
