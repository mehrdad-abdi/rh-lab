def extract_index_list(l1, l2, l3):
    # Initialize an empty list to store common elements
    common_elements = []
    
    # Iterate over the lists up to the length of the shortest list
    for i in range(min(len(l1), len(l2), len(l3))):
        # Check if the element at the current index is the same in all three lists
        if l1[i] == l2[i] == l3[i]:
            common_elements.append(l1[i])
    
    return common_elements

# Test cases to verify the correctness of the function
assert extract_index_list([1, 1, 3, 4, 5, 6, 7],[0, 1, 2, 3, 4, 5, 7],[0, 1, 2, 3, 4, 5, 7])==[1, 7]
assert extract_index_list([1, 1, 3, 4, 5, 6, 7],[0, 1, 2, 3, 4, 6, 5],[0, 1, 2, 3, 4, 6, 7])==[1, 6]
assert extract_index_list([1, 1, 3, 4, 6, 5, 6],[0, 1, 2, 3, 4, 5, 7],[0, 1, 2, 3, 4, 5, 7])==[1, 5]
assert extract_index_list([1, 2, 3, 4, 6, 6, 6],[0, 1, 2, 3, 4, 5, 7],[0, 1, 2, 3, 4, 5, 7])==[]
