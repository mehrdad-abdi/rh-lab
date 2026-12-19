def extract_index_list(l1, l2, l3):
    """
    Finds common elements from three lists based on the same index.

    Args:
    l1 (list): The first list of elements.
    l2 (list): The second list of elements.
    l3 (list): The third list of elements.

    Returns:
    list: A list containing common elements from the specified index.
    """
    common_elements = []
    for i in range(min(len(l1), len(l2), len(l3))):
        if l1[i] == l2[i] == l3[i]:
            common_elements.append(l1[i])
    return common_elements
