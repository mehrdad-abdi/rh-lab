def find_substring(string_list, substring):
    """
    Checks if a given substring is present as a substring in any of the strings within a list.

    Parameters:
    string_list (list): The list of strings to search through.
    substring (str): The substring to search for.

    Returns:
    bool: True if the substring is found in any string within the list, False otherwise.
    """
    for string in string_list:
        if substring in string:
            return True
    return False

# Check function with provided data points
assert find_substring(["red", "black", "white", "green", "orange"], "ack") == True
assert find_substring(["red", "black", "white", "green", "orange"], "abc") == False
assert find_substring(["red", "black", "white", "green", "orange"], "ange") == True
