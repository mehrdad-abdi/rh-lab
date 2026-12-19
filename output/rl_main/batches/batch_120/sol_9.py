def pack_consecutive_duplicates(lst):
    result = []
    current_group = [lst[0]]
    for element in lst[1:]:
        if element == current_group[-1]:
            current_group.append(element)
        else:
            result.append(current_group)
            current_group = [element]
    result.append(current_group)  # Add the last group
    return result
