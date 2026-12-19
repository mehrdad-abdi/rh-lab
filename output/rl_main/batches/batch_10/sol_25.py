def pack_consecutive_duplicates(arr):
    result = []
    temp = [arr[0]]
    for i in range(1, len(arr)):
        if arr[i] == arr[i-1]:
            temp.append(arr[i])
        else:
            result.append(temp)
            temp = [arr[i]]
    result.append(temp)
    return result
