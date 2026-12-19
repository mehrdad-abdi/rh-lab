def extract_index_list(l1, l2, l3):
    # Use list comprehension to find common elements under the same index
    common_elements = [element for i, element in enumerate(l1) if element == l2[i] == l3[i]]
    return common_elements
