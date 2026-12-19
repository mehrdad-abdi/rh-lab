def find_substring(string_list, target_substring):
    """
    Check if the target_substring is present as a substring in any of the strings in the string_list.
    
    Args:
    string_list (list of str): The list of strings to search through.
    target_substring (str): The substring to search for.
    
    Returns:
    bool: True if the substring is found, False otherwise.
    """
    for string in string_list:
        if target_substring in string:
            return True
    return False

# Check function with provided data points
assert find_substring(["red", "black", "white", "green", "orange"], "ack") == True
assert find_substring(["red", "black", "white", "green", "orange"], "abc") == False
assert find_substring(["red", "black", "white", "green", "orange"], "ange") == True
