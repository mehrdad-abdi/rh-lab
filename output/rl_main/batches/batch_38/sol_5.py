from typing import List, Any

def pack_consecutive_duplicates(lst: List[Any]) -> List[List[Any]]:
    result = []
    current_group = []
    for element in lst:
        if current_group and element != current_group[-1]:
            result.append(current_group)
            current_group = [element]
        else:
            current_group.append(element)
    if current_group:  # Append the last group if not empty
        result.append(current_group)
    return result
