def find_substring(lst, target):
    """
    Check if the target substring is present as a substring in any of the strings in the list.

    :param lst: List of strings to search within.
    :param target: Substring to search for.
    :return: True if the target substring is found in any string, False otherwise.
    """
    for string in lst:
        if target in string:
            return True
    return False
