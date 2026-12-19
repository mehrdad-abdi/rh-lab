def find_substring(lst, sub):
    """
    Checks if a given substring exists as a part of any string in a list.

    :param lst: List of strings to search within.
    :param sub: The substring to search for.
    :return: True if the substring is found in any string in the list, False otherwise.
    """
    for string in lst:
        if sub in string:
            return True
    return False

# Test cases
assert find_substring(["red", "black", "white", "green", "orange"],"ack")==True
assert find_substring(["red", "black", "white", "green", "orange"],"abc")==False
assert find_substring(["red", "black", "white", "green", "orange"],"ange")==True
