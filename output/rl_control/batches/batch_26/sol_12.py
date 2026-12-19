def find_substring(str_list, target):
    """
    This function checks if the target substring is present in the given list of string values.
    
    Args:
    str_list (list): A list of string values.
    target (str): The substring to search for in the list.
    
    Returns:
    bool: True if the target substring is found, False otherwise.
    """
    for item in str_list:
        if target in item:
            return True
    return False
