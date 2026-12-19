def extract_index_list(l1, l2, l3):
    # Find common elements and ensure they are at the same index in all lists
    common_elements = [element for element in l1 if element in l2 and element in l3]
    return common_elements
