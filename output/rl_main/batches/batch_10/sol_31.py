def pack_consecutive_duplicates(lst):
    if not lst:
        return []

    result = []
    current_chunk = [lst[0]]
    for element in lst[1:]:
        if element == current_chunk[-1]:
            current_chunk.append(element)
        else:
            result.append(current_chunk)
            current_chunk = [element]

    result.append(current_chunk)  # Add the last chunk

    return result
