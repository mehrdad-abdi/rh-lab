def extract_index_list(l1, l2, l3):
    # Find the intersection of the three lists
    result = [index for index in range(len(l1)) if l1[index] == l2[index] == l3[index]]
    return result
