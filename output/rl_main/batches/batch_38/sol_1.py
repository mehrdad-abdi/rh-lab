from typing import List, Any

def pack_consecutive_duplicates(lst: List[Any]) -> List[List[Any]]:
    result = []
    current_group = []
    for item in lst:
        if not current_group or item != current_group[-1]:
            current_group.append(item)
        else:
            result.append(current_group)
            current_group = [item]
    if current_group:  # Handle the case where the last item is not paired
        result.append(current_group)
    return result
