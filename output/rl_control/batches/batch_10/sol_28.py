def pack_consecutive_duplicates(lst):
    # Initialize an empty list to store the result
    result = []
    # Initialize an empty list to store the current sublist
    current_sublist = []
    # Iterate through the list
    for item in lst:
        # If the current sublist is empty or the current item is not equal to the last item in the current sublist
        if not current_sublist or item != current_sublist[-1]:
            # Append the current item to the current sublist
            current_sublist.append(item)
        else:
            # If the current item is equal to the last item in the current sublist, extend the current sublist
            current_sublist.extend([item])
    # Append the final current sublist to the result list
    result.append(current_sublist)
    # Return the result list
    return result
