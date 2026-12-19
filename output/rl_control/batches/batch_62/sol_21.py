from typing import List

def extract_index_list(list1: List[int], list2: List[int], list3: List[int]) -> List[int]:
    result = []
    for i in range(min(len(list1), len(list2), len(list3))):
        if list1[i] == list2[i] == list3[i]:
            result.append(list1[i])
    return result
