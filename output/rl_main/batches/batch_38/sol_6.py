def pack_consecutive_duplicates(lst):
    result = []
    current_group = []
    for item in lst:
        if current_group and item == current_group[-1]:
            current_group.append(item)
        else:
            if current_group:
                result.append(current_group)
            current_group = [item]
    if current_group:
        result.append(current_group)
    return result
