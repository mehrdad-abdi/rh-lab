def extract_index_list(list1, list2, list3):
    common_elements = []
    min_length = min(len(list1), len(list2), len(list3))
    for i in range(min_length):
        if list1[i] == list2[i] == list3[i]:
            common_elements.append(list1[i])
    return common_elements
