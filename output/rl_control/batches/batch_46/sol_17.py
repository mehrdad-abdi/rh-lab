def pack_consecutive_duplicates(lst):
    result = []
    current_group = []
    for i in range(len(lst)):
        if i == 0 or lst[i] != lst[i - 1]:
            if current_group:
                result.append(current_group)
                current_group = []
            current_group.append(lst[i])
        else:
            current_group.append(lst[i])
    if current_group:
        result.append(current_group)
    return result
