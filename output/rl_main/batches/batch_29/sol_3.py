def pack_consecutive_duplicates(arr):
    result = []
    if not arr:
        return result
    current_group = [arr[0]]
    for i in range(1, len(arr)):
        if arr[i] == current_group[-1]:
            current_group.append(arr[i])
        else:
            result.append(current_group)
            current_group = [arr[i]]
    result.append(current_group)  # Add the last group
    return result
