from typing import List, Any

def pack_consecutive_duplicates(lst: List[Any]) -> List[List[Any]]:
    result = []
    current_sublist = [lst[0]]
    for item in lst[1:]:
        if item == current_sublist[-1]:
            current_sublist.append(item)
        else:
            result.append(current_sublist)
            current_sublist = [item]
    result.append(current_sublist)  # Add the last sublist if not empty
    return result
