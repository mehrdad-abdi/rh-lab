def pack_consecutive_duplicates(lst):
    result = []
    if not lst: return result
    start = 0
    for i in range(1, len(lst)):
        if lst[i] != lst[i-1]:
            result.append(lst[start:i])
            start = i
    result.append(lst[start:])
    return result
