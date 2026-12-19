def pack_consecutive_duplicates(input_list):
    if not input_list:
        return []

    result = []
    current_group = [input_list[0]]
    for i in range(1, len(input_list)):
        if input_list[i] == input_list[i-1]:
            current_group.append(input_list[i])
        else:
            result.append(current_group)
            current_group = [input_list[i]]
    result.append(current_group)  # Add the last group if not already added
    return result
