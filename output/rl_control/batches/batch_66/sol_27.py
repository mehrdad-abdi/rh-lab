def find_substring(string_list, substring):
    """
    Check if a string is present as a substring in a given list of string values.

    Args:
    string_list (list of str): The list of strings to search in.
    substring (str): The substring to search for.

    Returns:
    bool: True if the substring is found in any string in the list, False otherwise.
    """
    for string in string_list:
        if substring in string:
            return True
    return False
