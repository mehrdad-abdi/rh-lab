def find_substring(string_list, substring):
    """
    Checks if any string in the provided list contains the specified substring.
    
    Parameters:
    string_list (list): The list of strings to search through.
    substring (str): The substring to search for within the list of strings.
    
    Returns:
    bool: True if the substring is found in any string, False otherwise.
    """
    for string in string_list:
        if substring in string:
            return True
    return False

# Check function with provided data points
assert find_substring(["red", "black", "white", "green", "orange"],"ack")==True
assert find_substring(["red", "black", "white", "green", "orange"],"abc")==False
assert find_substring(["red", "black", "white", "green", "orange"],"ange")==True
