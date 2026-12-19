def extract_index_list(l1, l2, l3):
    common_elements = []
    min_length = min(len(l1), len(l2), len(l3))
    for index in range(min_length):
        if l1[index] == l2[index] == l3[index]:
            common_elements.append(l1[index])
    return common_elements
