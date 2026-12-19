from collections import defaultdict

def pack_consecutive_duplicates(arr):
    """
    Pack consecutive duplicates of a given list elements into sublists.

    Parameters:
    arr (list): The input list.

    Returns:
    list: A list of sublists, where each sublist contains consecutive duplicate elements.
    """
    result = []
    current_group = []
    for element in arr:
        if current_group and element != current_group[-1]:
            result.append(current_group)
            current_group = []
        current_group.append(element)
    if current_group:
        result.append(current_group)
    return result
