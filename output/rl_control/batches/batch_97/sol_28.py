def find_substring(string_list, search_string):
    """
    Check if the search_string is a substring of any string in the string_list.
    
    Args:
    string_list (list of str): The list of strings to search within.
    search_string (str): The string to search for.
    
    Returns:
    bool: True if search_string is a substring of any string in string_list, False otherwise.
    """
    for string in string_list:
        if search_string in string:
            return True
    return False

# Test cases
assert find_substring(["red", "black", "white", "green", "orange"],"ack")==True
assert find_substring(["red", "black", "white", "green", "orange"],"abc")==False
assert find_substring(["red", "black", "white", "green", "orange"],"ange")==True
