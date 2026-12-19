def pack_consecutive_duplicates(arr):
    result = []
    current_sublist = [arr[0]]
    for i in range(1, len(arr)):
        if arr[i] == current_sublist[-1]:
            current_sublist.append(arr[i])
        else:
            result.append(current_sublist)
            current_sublist = [arr[i]]
    result.append(current_sublist)
    return result
