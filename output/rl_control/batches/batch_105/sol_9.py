def remove_Occ(input_str, char_to_remove):
    # Remove the first occurrence
    input_str = input_str.replace(char_to_remove, '', 1)
    
    # Remove the last occurrence
    input_str = input_str.replace(char_to_remove, '', -1)
    
    return input_str

# Test cases
assert remove_Occ("hello","l") == "heo"
assert remove_Occ("abcda","a") == "bcd"
assert remove_Occ("PHP","P") == "H"
