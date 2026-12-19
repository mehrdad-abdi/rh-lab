def extract_index_list(l1, l2, l3):
    """
    Find common elements from three lists based on their index.

    :param l1: First list of integers
    :param l2: Second list of integers
    :param l3: Third list of integers
    :return: A list of elements common to all three lists at the same index
    """
    common_elements = [element for index, element in enumerate(l1) if element == l2[index] == l3[index]]
    return common_elements

# Check function to verify the correctness of the solution
def check():
    assert extract_index_list([1, 1, 3, 4, 5, 6, 7],[0, 1, 2, 3, 4, 5, 7],[0, 1, 2, 3, 4, 5, 7])==[1, 7]
    assert extract_index_list([1, 1, 3, 4, 5, 6, 7],[0, 1, 2, 3, 4, 6, 5],[0, 1, 2, 3, 4, 6, 7])==[1, 6]
    assert extract_index_list([1, 1, 3, 4, 6, 5, 6],[0, 1, 2, 3, 4, 5, 7],[0, 1, 2, 3, 4, 5, 7])==[1, 5]
    assert extract_index_list([1, 2, 3, 4, 6, 6, 6],[0, 1, 2, 3, 4, 5, 7],[0, 1, 2, 3, 4, 5, 7])==[]
    print("All tests passed!")

check()
