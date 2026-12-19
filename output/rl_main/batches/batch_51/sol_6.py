def pack_consecutive_duplicates(input_list):
    result = []
    if not input_list:
        return result
    current_element = input_list[0]
    current_count = 1
    for element in input_list[1:]:
        if element == current_element:
            current_count += 1
        else:
            result.append([current_element] * current_count)
            current_element = element
            current_count = 1
    result.append([current_element] * current_count)
    return result
