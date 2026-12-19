def find_substring(string_list, search_string):
    """
    Check if the search_string is present in the string_list.

    Parameters:
    string_list (list of str): The list of strings to search through.
    search_string (str): The string to search for in the list.

    Returns:
    bool: True if the search_string is found in the string_list, False otherwise.
    """
    return search_string in string_list
