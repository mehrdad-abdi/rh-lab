def find_substring(string_list, target):
    """
    Check if any string in the list contains the target substring.

    Args:
    string_list (list): A list of strings to search within.
    target (str): The substring to search for.

    Returns:
    bool: True if any string in the list contains the target substring, False otherwise.
    """
    for string in string_list:
        if target in string:
            return True
    return False

# Test cases
assert find_substring(["red", "black", "white", "green", "orange"], "ack") == True
assert find_substring(["red", "black", "white", "green", "orange"], "abc") == False
assert find_substring(["red", "black", "white", "green", "orange"], "ange") == True
