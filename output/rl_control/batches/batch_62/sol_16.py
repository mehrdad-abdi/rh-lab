def extract_index_list(l1, l2, l3):
    """
    Finds common elements from three lists based on the same index.
    
    Parameters:
    l1 (list): The first list of elements.
    l2 (list): The second list of elements.
    l3 (list): The third list of elements.
    
    Returns:
    list: A list containing elements that are common in all three lists under the same index.
    """
    result = []
    for i in range(min(len(l1), len(l2), len(l3))):
        if l1[i] == l2[i] == l3[i]:
            result.append(l1[i])
    return result
