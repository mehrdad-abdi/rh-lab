def pack_consecutive_duplicates(arr):
    if not arr:
        return []
    
    result = [[arr[0]]]
    for i in range(1, len(arr)):
        if arr[i] == result[-1][0]:
            result[-1].append(arr[i])
        else:
            result.append([arr[i]])
    return result
