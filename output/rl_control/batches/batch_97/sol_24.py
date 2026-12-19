def find_substring(string_list, substring):
    """
    Check if any string in the given list contains the specified substring.

    Args:
    string_list (list of str): The list of strings to search within.
    substring (str): The substring to search for.

    Returns:
    bool: True if the substring is found in any string in the list, False otherwise.
    """
    for string in string_list:
        if substring in string:
            return True
    return False

# Check function with provided data points
assert find_substring(["red", "black", "white", "green", "orange"], "ack") == True
assert find_substring(["red", "black", "white", "green", "orange"], "abc") == False
assert find_substring(["red", "black", "white", "green", "orange"], "ange") == True
