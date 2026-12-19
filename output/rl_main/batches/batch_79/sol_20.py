def pack_consecutive_duplicates(input_list):
    result = []
    current_group = [input_list[0]]
    for item in input_list[1:]:
        if item == current_group[-1]:
            current_group.append(item)
        else:
            result.append(current_group)
            current_group = [item]
    result.append(current_group)
    return result
