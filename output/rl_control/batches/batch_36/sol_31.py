def extract_index_list(l1, l2, l3):
    return [element for index, element in enumerate(l1) if element == l2[index] == l3[index]]
