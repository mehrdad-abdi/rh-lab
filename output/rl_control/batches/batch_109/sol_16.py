def find_substring(string_list, substring):
    """
    Check if a substring is present in any string within a given list.

    Parameters:
    - string_list (list): The list of strings to search within.
    - substring (str): The substring to search for.

    Returns:
    - bool: True if the substring is found in any string in the list, False otherwise.
    """
    for string in string_list:
        if substring in string:
            return True
    return False

# Check function with provided data points
assert find_substring(["red", "black", "white", "green", "orange"],"ack")==True
assert find_substring(["red", "black", "white", "green", "orange"],"abc")==False
assert find_substring(["red", "black", "white", "green", "orange"],"ange")==True
