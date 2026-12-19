from typing import List

def extract_index_list(list1: List[int], list2: List[int], list3: List[int]) -> List[int]:
    result = []
    min_length = min(len(list1), len(list2), len(list3))
    for i in range(min_length):
        if list1[i] == list2[i] == list3[i]:
            result.append(list1[i])
    return result

# Check function with provided data points
def check_solution():
    assert extract_index_list([1, 1, 3, 4, 5, 6, 7],[0, 1, 2, 3, 4, 5, 7],[0, 1, 2, 3, 4, 5, 7])==[1, 7]
    assert extract_index_list([1, 1, 3, 4, 5, 6, 7],[0, 1, 2, 3, 4, 6, 5],[0, 1, 2, 3, 4, 6, 7])==[1, 6]
    assert extract_index_list([1, 1, 3, 4, 6, 5, 6],[0, 1, 2, 3, 4, 5, 7],[0, 1, 2, 3, 4, 5, 7])==[1, 5]
    assert extract_index_list([1, 2, 3, 4, 6, 6, 6],[0, 1, 2, 3, 4, 5, 7],[0, 1, 2, 3, 4, 5, 7])==[]
    print("All checks passed!")

check_solution()
