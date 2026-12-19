def extract_index_list(l1, l2, l3):
    common_indices = set(range(min(len(l1), len(l2), len(l3))))
    common_elements = []
    for idx in common_indices:
        if l1[idx] == l2[idx] == l3[idx]:
            common_elements.append(l1[idx])
    return common_elements
