def pack_consecutive_duplicates(lst):
    result = []
    current_group = []
    for element in lst:
        if current_group and element == current_group[-1]:
            current_group.append(element)
        else:
            if current_group:
                result.append(current_group)
            current_group = [element]
    if current_group:
        result.append(current_group)
    return result
