def pack_consecutive_duplicates(arr):
    if not arr:
        return []
    
    result = []
    current = [arr[0]]
    
    for i in range(1, len(arr)):
        if arr[i] == arr[i-1]:
            current.append(arr[i])
        else:
            result.append(current)
            current = [arr[i]]
    
    result.append(current)
    return result
