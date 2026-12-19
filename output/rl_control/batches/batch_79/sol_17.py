def pack_consecutive_duplicates(input_list):
    if not input_list:
        return []
    
    result = []
    current_sublist = [input_list[0]]
    for element in input_list[1:]:
        if element == current_sublist[-1]:
            current_sublist.append(element)
        else:
            result.append(current_sublist)
            current_sublist = [element]
    
    result.append(current_sublist)
    return result
