def find_substring(strings, substr):
    """
    Check if a given substring is present in any of the strings in the list.

    Args:
    strings (list of str): The list of strings to search through.
    substr (str): The substring to search for.

    Returns:
    bool: True if the substring is found in any string, False otherwise.
    """
    return any(substr in string for string in strings)

# Test cases
assert find_substring(["red", "black", "white", "green", "orange"], "ack") == True
assert find_substring(["red", "black", "white", "green", "orange"], "abc") == False
assert find_substring(["red", "black", "white", "green", "orange"], "ange") == True
