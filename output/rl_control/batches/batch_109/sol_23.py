def find_substring(strings, substring):
    """
    Check if a substring is present in any string within a given list of strings.

    :param strings: List of strings to search within.
    :param substring: The substring to search for.
    :return: True if the substring is found in any string, False otherwise.
    """
    for string in strings:
        if substring in string:
            return True
    return False

# Check function with provided data points
assert find_substring(["red", "black", "white", "green", "orange"], "ack") == True
assert find_substring(["red", "black", "white", "green", "orange"], "abc") == False
assert find_substring(["red", "black", "white", "green", "orange"], "ange") == True
