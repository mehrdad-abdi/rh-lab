def find_substring(string_list, target_substring):
    """
    Check if any string in the given list contains the target substring.

    Parameters:
    string_list (list): A list of strings to search through.
    target_substring (str): The substring to search for within each string.

    Returns:
    bool: True if any string in the list contains the target substring, False otherwise.
    """
    for string in string_list:
        if target_substring in string:
            return True
    return False

# Test cases
assert find_substring(["red", "black", "white", "green", "orange"], "ack") == True
assert find_substring(["red", "black", "white", "green", "orange"], "abc") == False
assert find_substring(["red", "black", "white", "green", "orange"], "ange") == True
