def pack_consecutive_duplicates(lst):
    # Initialize an empty list to store the result
    result = []
    # Initialize an empty list to store the current sublist
    current_sublist = []
    # Iterate through the given list
    for i in range(len(lst)):
        # If the current sublist is empty or the current element is different from the last element in the sublist
        if not current_sublist or lst[i] != current_sublist[-1]:
            # If the sublist is not empty, append it to the result
            if current_sublist:
                result.append(current_sublist)
            # Reset the current sublist to the current element
            current_sublist = [lst[i]]
        else:
            # If the current element is the same as the last element in the sublist, add it to the sublist
            current_sublist.append(lst[i])
    # If the sublist is not empty, append it to the result
    if current_sublist:
        result.append(current_sublist)
    # Return the result
    return result
