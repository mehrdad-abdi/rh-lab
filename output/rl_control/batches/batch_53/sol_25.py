def find_substring(lst, s):
    """
    Check if any string in the list contains the substring 's'.
    
    :param lst: List of strings to search within.
    :param s: Substring to search for.
    :return: True if any string contains the substring, False otherwise.
    """
    return any(s in item for item in lst)
