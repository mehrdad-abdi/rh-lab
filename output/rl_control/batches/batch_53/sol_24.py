def find_substring(lst, str):
    """
    Check if a substring is present in a given list of string values.

    Args:
    lst (list): A list of strings.
    str (str): The substring to search for.

    Returns:
    bool: True if the substring is found, False otherwise.
    """
    return any(substring in string for string in lst)

# Test cases
assert find_substring(["red", "black", "white", "green", "orange"],"ack")==True
assert find_substring(["red", "black", "white", "green", "orange"],"abc")==False
assert find_substring(["red", "black", "white", "green", "orange"],"ange")==True
