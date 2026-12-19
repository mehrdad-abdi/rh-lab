def pack_consecutive_duplicates(l):
    if not l:
        return []
    
    result = []
    start = l[0]
    for i in range(1, len(l)):
        if l[i] != start:
            result.append([start])
            start = l[i]
    result.append([start])
    return result
