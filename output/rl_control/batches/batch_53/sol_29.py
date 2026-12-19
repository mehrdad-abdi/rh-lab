def find_substring(lst, target):
    """
    Check if a target substring is present in any string within a list of strings.

    Args:
    lst (list): The list of strings to search within.
    target (str): The substring to search for.

    Returns:
    bool: True if the target substring is found in any string in the list, False otherwise.
    """
    return any(target in item for item in lst)
