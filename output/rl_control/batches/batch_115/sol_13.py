def find_substring(string_list, substring):
    """
    Check if a given substring exists within any of the strings in the provided list.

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

# Test cases
assert find_substring(["red", "black", "white", "green", "orange"], "ack") == True
assert find_substring(["red", "black", "white", "green", "orange"], "abc") == False
assert find_substring(["red", "black", "white", "green", "orange"], "ange") == True
