def pack_consecutive_duplicates(lst):
    # Initialize an empty list to store the result
    result = []
    # Initialize an empty list to store the current sublist
    current_sublist = []
    # Iterate through the list
    for item in lst:
        # If the current sublist is empty or the item matches the last item in the sublist
        if not current_sublist or item == current_sublist[-1]:
            # Add the item to the current sublist
            current_sublist.append(item)
        else:
            # If the current sublist is not empty, append it to the result and start a new sublist with the current item
            result.append(current_sublist)
            current_sublist = [item]
    # Append the last sublist to the result
    result.append(current_sublist)
    # Return the result
    return result
