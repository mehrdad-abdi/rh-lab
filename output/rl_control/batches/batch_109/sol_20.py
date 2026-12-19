def find_substring(list_of_strings, substring):
    """
    Checks if a given substring is present as a substring in any of the strings in the provided list.

    Args:
    list_of_strings (list): A list of strings to search through.
    substring (str): The substring to look for within the strings.

    Returns:
    bool: True if the substring is found in any string, False otherwise.
    """
    for string in list_of_strings:
        if substring in string:
            return True
    return False

# Check function with provided data points
assert find_substring(["red", "black", "white", "green", "orange"], "ack") == True
assert find_substring(["red", "black", "white", "green", "orange"], "abc") == False
assert find_substring(["red", "black", "white", "green", "orange"], "ange") == True
