def pack_consecutive_duplicates(input_list):
    # Initialize variables to keep track of the current sublist and the previous element
    current_sublist = []
    prev_element = None
    
    # Iterate through each element in the input list
    for element in input_list:
        # If the current element is the same as the previous element, add it to the current sublist
        if element == prev_element:
            current_sublist.append(element)
        else:
            # If the current sublist has elements, add it to the output list and start a new sublist with the current element
            if current_sublist:
                output_list.append(current_sublist)
            current_sublist = [element]
        # Update the previous element to the current element
        prev_element = element
    
    # Add the last sublist to the output list if it has elements
    if current_sublist:
        output_list.append(current_sublist)
    
    return output_list
