def remove_Occ(string, char):
    # Initialize pointers for the first and last occurrences
    first_index = -1
    last_index = -1
    
    # Find the index of the first occurrence
    for i in range(len(string)):
        if string[i] == char:
            first_index = i
            break
    
    # Find the index of the last occurrence
    for i in range(len(string) - 1, -1, -1):
        if string[i] == char:
            last_index = i
            break
    
    # If the character is not found in the string, return the string as is
    if first_index == -1 or last_index == -1:
        return string
    
    # Remove the first occurrence and then the last occurrence
    modified_string = string[:first_index] + string[first_index+1:last_index] + string[last_index+1:]
    
    return modified_string
