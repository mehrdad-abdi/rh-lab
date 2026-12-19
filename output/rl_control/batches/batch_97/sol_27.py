def find_substring(words, substring):
    """
    Check if a given substring is present in any of the strings in the list.

    Args:
    words (list of str): The list of strings to search through.
    substring (str): The substring to search for.

    Returns:
    bool: True if the substring is found in any string, False otherwise.
    """
    for word in words:
        if substring in word:
            return True
    return False

# Check function with provided data points
assert find_substring(["red", "black", "white", "green", "orange"], "ack") == True
assert find_substring(["red", "black", "white", "green", "orange"], "abc") == False
assert find_substring(["red", "black", "white", "green", "orange"], "ange") == True
