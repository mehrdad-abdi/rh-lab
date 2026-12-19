def extract_index_list(l1, l2, l3):
    """
    Finds common elements in three lists based on the same index.

    Args:
    l1 (list): The first list.
    l2 (list): The second list.
    l3 (list): The third list.

    Returns:
    list: A list of common elements found in all three lists.
    """
    common_elements = [element for index, element in enumerate(l1) if element == l2[index] == l3[index]]
    return common_elements

# Check function with provided data points
assert extract_index_list([1, 1, 3, 4, 5, 6, 7],[0, 1, 2, 3, 4, 5, 7],[0, 1, 2, 3, 4, 5, 7])==[1, 7]
assert extract_index_list([1, 1, 3, 4, 5, 6, 7],[0, 1, 2, 3, 4, 6, 5],[0, 1, 2, 3, 4, 6, 7])==[1, 6]
assert extract_index_list([1, 1, 3, 4, 6, 5, 6],[0, 1, 2, 3, 4, 5, 7],[0, 1, 2, 3, 4, 5, 7])==[1, 5]
assert extract_index_list([1, 2, 3, 4, 6, 6, 6],[0, 1, 2, 3, 4, 5, 7],[0, 1, 2, 3, 4, 5, 7])==[]
