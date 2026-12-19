def pack_consecutive_duplicates(arr):
    result = []
    current_chunk = []
    for element in arr:
        if current_chunk and current_chunk[-1] == element:
            current_chunk.append(element)
        else:
            if current_chunk:
                result.append(current_chunk)
            current_chunk = [element]
    if current_chunk:
        result.append(current_chunk)
    return result
