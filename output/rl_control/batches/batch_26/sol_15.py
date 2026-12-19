def find_substring(lst, substring):
    """
    Check if a given substring exists in any of the string values in the list.

    Args:
    lst (list): A list of string values.
    substring (str): The substring to search for.

    Returns:
    bool: True if the substring is found in any string in the list, False otherwise.
    """
    for item in lst:
        if substring in item:
            return True
    return False
