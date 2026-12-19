from typing import List

def pack_consecutive_duplicates(lst: List) -> List[List]:
    if not lst:
        return []
    
    result = []
    current_sublist = [lst[0]]
    
    for item in lst[1:]:
        if item == current_sublist[-1]:
            current_sublist.append(item)
        else:
            result.append(current_sublist)
            current_sublist = [item]
    
    result.append(current_sublist)
    return result
