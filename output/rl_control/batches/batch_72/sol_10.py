def remove_Occ(string, char):
    # Find the first occurrence of the character
    first_index = string.find(char)
    # Find the last occurrence of the character
    last_index = string.rfind(char)
    
    # Check if the character is present in the string
    if first_index == -1 or last_index == -1:
        return string  # Return the original string if the character is not found
    
    # Remove the first occurrence
    string = string[:first_index] + string[first_index+1:]
    # Remove the last occurrence
    string = string[:last_index] + string[last_index+1:]
    
    return string

# Test cases
assert remove_Occ("hello","l") == "heo"
assert remove_Occ("abcda","a") == "bcd"
assert remove_Occ("PHP","P") == "H"
