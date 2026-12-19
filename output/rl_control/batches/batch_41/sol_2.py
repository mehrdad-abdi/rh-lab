def find_substring(strings, substring):
    """
    Check if a substring is present as a substring in a given list of string values.

    Parameters:
    strings (list): The list of string values to search through.
    substring (str): The substring to search for within the list.

    Returns:
    bool: True if the substring is found in the list, False otherwise.
    """
    return any(substring in s for s in strings)

# Check function with provided data points
assert find_substring(["red", "black", "white", "green", "orange"],"ack")==True
assert find_substring(["red", "black", "white", "green", "orange"],"abc")==False
assert find_substring(["red", "black", "white", "green", "orange"],"ange")==True
