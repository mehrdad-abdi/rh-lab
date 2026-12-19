def find_substring(strings, target):
    """
    Check if any string in the list contains the target substring.

    Args:
    strings (list of str): The list of strings to search through.
    target (str): The substring to search for.

    Returns:
    bool: True if any string contains the target substring, False otherwise.
    """
    for string in strings:
        if target in string:
            return True
    return False

# Check function with provided data points
assert find_substring(["red", "black", "white", "green", "orange"], "ack") == True
assert find_substring(["red", "black", "white", "green", "orange"], "abc") == False
assert find_substring(["red", "black", "white", "green", "orange"], "ange") == True
