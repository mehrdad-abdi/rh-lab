def pack_consecutive_duplicates(lst):
    result = []
    if not lst:
        return result
    current_chunk = [lst[0]]
    for i in range(1, len(lst)):
        if lst[i] == lst[i - 1]:
            current_chunk.append(lst[i])
        else:
            result.append(current_chunk)
            current_chunk = [lst[i]]
    result.append(current_chunk)  # Add the last chunk
    return result
