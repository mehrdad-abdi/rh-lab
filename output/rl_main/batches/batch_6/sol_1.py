def extract_index_list(l1, l2, l3):
    # Find the common elements from all three lists
    common_elements = [i for i in l1 if i in l2 and i in l3]
    return common_elements
