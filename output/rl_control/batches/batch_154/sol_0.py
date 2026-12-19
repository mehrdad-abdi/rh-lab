def find_substring(string_list, target_substring):
    """
    Checks if the target_substring is present as a substring in any of the strings in the string_list.

    Args:
    string_list: A list of strings to search through.
    target_substring: The substring to search for.

    Returns:
    True if the target_substring is found as a substring in any string, False otherwise.
    """
    for string in string_list:
        if target_substring in string:
            return True
    return False

# Check function with provided data points
assert find_substring(["red", "black", "white", "green", "orange"],"ack")==True
assert find_substring(["red", "black", "white", "green", "orange"],"abc")==False
assert find_substring(["red", "black", "white", "green", "orange"],"ange")==True
