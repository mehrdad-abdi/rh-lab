def find_substring(strings, target):
    """
    Check if the target string is present as a substring in any of the strings in the given list.

    :param strings: List of strings to search within.
    :param target: String to search for.
    :return: True if the target is found as a substring, False otherwise.
    """
    for string in strings:
        if target in string:
            return True
    return False

# Test cases
assert find_substring(["red", "black", "white", "green", "orange"], "ack") == True
assert find_substring(["red", "black", "white", "green", "orange"], "abc") == False
assert find_substring(["red", "black", "white", "green", "orange"], "ange") == True
