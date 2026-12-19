def extract_index_list(l1, l2, l3):
    # Find the common elements based on their indices in all three lists
    common_indices = set(l1) & set(l2) & set(l3)
    # Extract the elements from the original lists at the common indices
    common_elements = [l1[index] for index in common_indices]
    return common_elements
