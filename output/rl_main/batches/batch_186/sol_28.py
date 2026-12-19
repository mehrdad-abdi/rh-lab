def pack_consecutive_duplicates(lst):
    result = []
    current_sublist = [lst[0]]
    
    for element in lst[1:]:
        if element == current_sublist[-1]:
            current_sublist.append(element)
        else:
            result.append(current_sublist)
            current_sublist = [element]
    
    result.append(current_sublist)
    return result
