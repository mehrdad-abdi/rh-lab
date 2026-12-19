from collections import defaultdict

def pack_consecutive_duplicates(arr):
    """
    Pack consecutive duplicates of a given list elements into sublists.

    :param arr: List of elements to be processed
    :return: A list of sublists, each containing consecutive duplicates
    """
    count_map = defaultdict(int)
    current_group = []
    for element in arr:
        count_map[element] += 1
        if count_map[element] == 1:
            current_group.append(element)
        elif count_map[element] > 1:
            if current_group:
                current_group.append(element)
                result.append(current_group)
                current_group = []
    if current_group:
        result.append(current_group)
    return result
