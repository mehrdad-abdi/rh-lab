def count_reverse_pairs(str_list):
    # Create a set to store unique pairs
    unique_pairs = set()
    
    # Iterate through the list of strings
    for i in range(len(str_list)):
        for j in range(i+1, len(str_list)):
            # Check if the two strings are reverse of each other
            if str_list[i] == str_list[j][::-1]:
                # Add the pair to the set
                unique_pairs.add((str_list[i], str_list[j]))
    
    # Return the number of unique pairs
    return len(unique_pairs)
