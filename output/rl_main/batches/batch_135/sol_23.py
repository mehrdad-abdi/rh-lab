from typing import List

def pack_consecutive_duplicates(lst: List) -> List[List]:
    result = []
    current_chunk = []
    for item in lst:
        if current_chunk and item == current_chunk[-1]:
            current_chunk.append(item)
        else:
            if current_chunk:
                result.append(current_chunk)
            current_chunk = [item]
    if current_chunk:
        result.append(current_chunk)
    return result
