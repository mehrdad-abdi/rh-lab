def pack_consecutive_duplicates(lst):
    """
    Pack consecutive duplicates of a given list elements into sublists.

    :param lst: List of elements.
    :return: A list of lists where each sublist contains consecutive duplicates.
    """
    if not lst:
        return []
    
    result = []
    current_group = [lst[0]]
    for item in lst[1:]:
        if item == current_group[-1]:
            current_group.append(item)
        else:
            result.append(current_group)
            current_group = [item]
    result.append(current_group)  # Add the last group if it's not empty
    return result
