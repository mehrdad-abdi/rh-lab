def pack_consecutive_duplicates(input_list):
    if not input_list:
        return []
    
    result = []
    current_sublist = [input_list[0]]
    
    for i in range(1, len(input_list)):
        if input_list[i] == current_sublist[-1]:
            current_sublist.append(input_list[i])
        else:
            result.append(current_sublist)
            current_sublist = [input_list[i]]
    
    result.append(current_sublist)
    return result
