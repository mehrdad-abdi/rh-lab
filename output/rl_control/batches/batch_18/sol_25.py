def count_reverse_pairs(s_list):
    reverse_pairs_count = 0
    # Create a dictionary to store the reverse of each string
    reverse_dict = {s[::-1]: True for s in s_list}
    
    # Iterate through each string in the list
    for s in s_list:
        # Check if the reverse of the string exists in the dictionary
        if s[::-1] in reverse_dict:
            # Increment the count if the reverse exists
            reverse_pairs_count += 1
    
    # Return the total count of reverse pairs
    return reverse_pairs_count
