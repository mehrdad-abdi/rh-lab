def pack_consecutive_duplicates(input_list):
    if not input_list:
        return []
    
    result = []
    current_sublist = [input_list[0]]
    
    for item in input_list[1:]:
        if item == current_sublist[-1]:
            current_sublist.append(item)
        else:
            result.append(current_sublist)
            current_sublist = [item]
    
    result.append(current_sublist)
    return result
