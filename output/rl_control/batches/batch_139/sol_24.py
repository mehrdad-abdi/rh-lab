def find_substring(string_list, target_substring):
    """
    Check if a target substring is present as a substring in any string within a list.

    :param string_list: List of strings to search within.
    :param target_substring: The substring to search for.
    :return: True if the substring is found in any string, False otherwise.
    """
    for string in string_list:
        if target_substring in string:
            return True
    return False

# Test cases
assert find_substring(["red", "black", "white", "green", "orange"], "ack") == True
assert find_substring(["red", "black", "white", "green", "orange"], "abc") == False
assert find_substring(["red", "black", "white", "green", "orange"], "ange") == True
