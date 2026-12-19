def pack_consecutive_duplicates(lst):
    result = []
    if not lst:
        return result
    current_element = lst[0]
    current_count = 1
    for element in lst[1:]:
        if element == current_element:
            current_count += 1
        else:
            result.append([current_element] * current_count)
            current_element = element
            current_count = 1
    result.append([current_element] * current_count)
    return result
