def extract_index_list(l1, l2, l3):
    common_elements = []
    for index in range(len(l1)):
        if l1[index] == l2[index] == l3[index]:
            common_elements.append(l1[index])
    return common_elements
