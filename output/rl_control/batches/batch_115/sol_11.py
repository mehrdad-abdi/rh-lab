def find_substring(string_list, target_substring):
    """
    Check if a given substring is present in any string within a list of strings.

    Parameters:
    - string_list: List of strings to search within.
    - target_substring: The substring to search for.

    Returns:
    - True if the substring is found in any string within the list, False otherwise.
    """
    for string in string_list:
        if target_substring in string:
            return True
    return False

# Test cases
assert find_substring(["red", "black", "white", "green", "orange"], "ack") == True
assert find_substring(["red", "black", "white", "green", "orange"], "abc") == False
assert find_substring(["red", "black", "white", "green", "orange"], "ange") == True
