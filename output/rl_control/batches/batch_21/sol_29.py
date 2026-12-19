def extract_index_list(list1, list2, list3):
    # Find the common elements using set intersection
    common_elements = list(set(list1) & set(list2) & set(list3))
    # Extract elements from all lists that match the common elements
    result = [element for element in common_elements for i in range(len(list1)) if list1[i] == element and list2[i] == element and list3[i] == element]
    return result
