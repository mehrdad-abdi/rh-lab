from typing import List

def pack_consecutive_duplicates(input_list: List) -> List[List]:
    """
    Packs consecutive duplicates of elements in a list into sublists.

    :param input_list: List of elements to be processed.
    :return: A list of sublists, where each sublist contains consecutive duplicates of the same element.
    """
    if not input_list:
        return []

    result = []
    current_sublist = [input_list[0]]
    for i in range(1, len(input_list)):
        if input_list[i] == current_sublist[-1]:
            current_sublist.append(input_list[i])
        else:
            result.append(current_sublist)
            current_sublist = [input_list[i]]
    result.append(current_sublist)  # Append the last sublist
    return result

# Check function to verify the correctness of the solution
def check_function():
    assert pack_consecutive_duplicates([0, 0, 1, 2, 3, 4, 4, 5, 6, 6, 6, 7, 8, 9, 4, 4]) == [[0, 0], [1], [2], [3], [4, 4], [5], [6, 6, 6], [7], [8], [9], [4, 4]]
    assert pack_consecutive_duplicates([10, 10, 15, 19, 18, 18, 17, 26, 26, 17, 18, 10]) == [[10, 10], [15], [19], [18, 18], [17], [26, 26], [17], [18], [10]]
    assert pack_consecutive_duplicates(['a', 'a', 'b', 'c', 'd', 'd']) == [['a', 'a'], ['b'], ['c'], ['d', 'd']]
    print("All checks passed.")

check_function()
