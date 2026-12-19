def extract_index_list(list1, list2, list3):
    common_elements = [element for element in list1 if element in list2 and element in list3]
    return common_elements
